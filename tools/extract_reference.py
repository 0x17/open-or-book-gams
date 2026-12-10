"""Collect reference objective values from the upstream notebooks.

Usage: python tools/extract_reference.py [--rerun] <path to open-optimization-or-book checkout>

Reads the solver logs stored in the *_gurobi.ipynb / *_pulp.ipynb notebooks of
optimization-examples/ ("how": "extracted"). With --rerun it also executes every
*_pulp.ipynb (needs tools/requirements.txt) and records its objective for
models without saved output ("how": "rerun"). Writes tests/reference.json;
entries marked "how": "manual" are kept as they are. Model names use
underscores ("knapsack-capital-allocation" becomes "knapsack_capital_allocation").
"""

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

EXAMPLES = "Intro-Math-Programming/baseText/optimization/optimization-examples"
REFERENCE = Path(__file__).resolve().parent.parent / "tests" / "reference.json"

# Gurobi: "Best objective 5.5e+00" / "Optimal objective  6.5e+00"; CBC (PuLP): "Objective value:   5.5"
OBJECTIVE = re.compile(r"(?:Best objective|Optimal objective|Objective value:)\s+([-+0-9.eE]+)")

# Runs in a separate Python process: executes the notebook's code cells, then
# reports the objective of the solved LpProblem found among its variables.
RUNNER = """
import json, sys, pulp
cells = json.load(open(sys.argv[1]))["cells"]
code = "\\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
ns = {}
exec(code, ns)
probs = [v for v in ns.values() if isinstance(v, pulp.LpProblem)]
assert len(probs) == 1 and probs[0].status == pulp.LpStatusOptimal, "expected one solved LpProblem"
print("RESULT " + json.dumps({"objective": pulp.value(probs[0].objective), "pulp": pulp.__version__}))
"""


def model_name(notebook: Path) -> str:
    return re.sub(r"[_-](gurobi|pulp)$", "", notebook.stem).replace("-", "_")


def saved_output(notebook: Path) -> str:
    cells = json.loads(notebook.read_text())["cells"]
    texts = [out.get("text", "") for cell in cells for out in cell.get("outputs", [])]
    return "".join("".join(t) if isinstance(t, list) else t for t in texts)


def rerun(notebook: Path) -> dict:
    run = subprocess.run([sys.executable, "-I", "-c", RUNNER, str(notebook)],
                         capture_output=True, text=True)
    if run.returncode != 0:
        sys.exit(f"{notebook.name} failed:\n{run.stderr}")
    return json.loads(run.stdout.rsplit("RESULT ", 1)[1])


def main(upstream: Path, do_rerun: bool) -> None:
    commit = subprocess.run(["git", "-C", str(upstream), "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    notebooks = sorted((upstream / EXAMPLES).glob("*.ipynb"))

    found: dict[str, dict[str, float]] = {}
    for nb in notebooks:
        values = OBJECTIVE.findall(saved_output(nb))
        if values:
            found.setdefault(model_name(nb), {})[nb.name] = float(values[-1])

    reference = json.loads(REFERENCE.read_text()) if REFERENCE.exists() else {}
    for name, sources in found.items():
        if reference.get(name, {}).get("how") == "manual":
            continue
        if len(set(sources.values())) > 1:
            print(f"WARNING {name}: notebooks disagree {sources}, skipped")
            continue
        reference[name] = {"objective": next(iter(sources.values())), "how": "extracted",
                           "sources": sorted(sources), "upstream_commit": commit}

    for nb in notebooks if do_rerun else []:
        if not nb.stem.endswith("pulp"):
            continue
        name, result = model_name(nb), rerun(nb)
        entry = reference.get(name)
        if entry and entry["how"] != "rerun":
            if not math.isclose(result["objective"], entry["objective"], rel_tol=1e-4):
                print(f"WARNING {name}: rerun gives {result['objective']}, reference has {entry['objective']}")
            continue
        reference[name] = {"objective": result["objective"], "how": "rerun", "sources": [nb.name],
                           "upstream_commit": commit, "pulp": result["pulp"]}

    REFERENCE.write_text(json.dumps(dict(sorted(reference.items())), indent=2) + "\n")
    print(f"{len(found)} models with saved output, {len(reference)} references in {REFERENCE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--rerun", action="store_true", help="also execute the PuLP notebooks")
    parser.add_argument("upstream", type=Path, help="open-optimization-or-book checkout")
    args = parser.parse_args()
    main(args.upstream, args.rerun)
