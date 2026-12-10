"""Collect reference objective values from the upstream notebooks' saved outputs.

Usage: python tools/extract_reference.py <path to open-optimization-or-book checkout>

Reads the solver logs stored in the *_gurobi.ipynb / *_pulp.ipynb notebooks of
optimization-examples/ and writes tests/reference.json. Entries marked
"how": "manual" in an existing reference.json are kept as they are.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

EXAMPLES = "Intro-Math-Programming/baseText/optimization/optimization-examples"
REFERENCE = Path(__file__).resolve().parent.parent / "tests" / "reference.json"

# Gurobi: "Best objective 5.5e+00" / "Optimal objective  6.5e+00"; CBC (PuLP): "Objective value:   5.5"
OBJECTIVE = re.compile(r"(?:Best objective|Optimal objective|Objective value:)\s+([-+0-9.eE]+)")


def saved_output(notebook: Path) -> str:
    cells = json.loads(notebook.read_text())["cells"]
    texts = [out.get("text", "") for cell in cells for out in cell.get("outputs", [])]
    return "".join("".join(t) if isinstance(t, list) else t for t in texts)


def main(upstream: Path) -> None:
    commit = subprocess.run(["git", "-C", str(upstream), "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    found: dict[str, dict[str, float]] = {}
    for nb in sorted((upstream / EXAMPLES).glob("*.ipynb")):
        name = re.sub(r"[_-](gurobi|pulp)$", "", nb.stem)
        values = OBJECTIVE.findall(saved_output(nb))
        if values:
            found.setdefault(name, {})[nb.name] = float(values[-1])

    reference = json.loads(REFERENCE.read_text()) if REFERENCE.exists() else {}
    for name, sources in found.items():
        if reference.get(name, {}).get("how") == "manual":
            continue
        if len(set(sources.values())) > 1:
            print(f"WARNING {name}: notebooks disagree {sources}, skipped")
            continue
        reference[name] = {"objective": next(iter(sources.values())), "how": "extracted",
                           "sources": sorted(sources), "upstream_commit": commit}

    REFERENCE.write_text(json.dumps(dict(sorted(reference.items())), indent=2) + "\n")
    print(f"{len(found)} models with saved output, {len(reference)} references in {REFERENCE}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
