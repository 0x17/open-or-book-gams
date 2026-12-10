"""Solve every model in models/ as .gms and .py and check status and objective.

The GAMS system used for the .gms files is $GAMS_SYSDIR if set, otherwise the
one bundled with GAMSPy (gamspy_base). Each .gms minimizes or maximizes a
free variable z; each .py has a main() that solves and returns the gp.Model.
"""

import functools
import importlib.util
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

import gamspy as gp
import gamspy_base
import pytest

ROOT = Path(__file__).resolve().parent.parent
MODELS = sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir())
REFERENCE = json.loads((ROOT / "tests" / "reference.json").read_text())

# 1 Optimal, 2 Locally Optimal, 8 Integer Solution (within the optcr gap)
GOOD_GMS_STATUS = {1, 2, 8}
GOOD_PY_STATUS = {gp.ModelStatus.OptimalGlobal, gp.ModelStatus.OptimalLocal, gp.ModelStatus.Integer}


def approx(value):
    # rel=1e-4 matches the default relative MIP gap (optcr) of GAMS
    return pytest.approx(value, rel=1e-4, abs=1e-6)


@functools.cache
def solve_gms(name: str, *args: str) -> tuple[int, float]:
    gams = Path(os.environ.get("GAMS_SYSDIR", gamspy_base.directory)) / "gams"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([str(gams), str(ROOT / "models" / name / f"{name}.gms"),
                        "lo=0", "o=model.lst", "gdx=model.gdx", *args], cwd=tmp, check=True)
        # models that solve repeatedly (tsp) report one status per solve; take the last
        status = re.findall(r"\*\*\*\* MODEL STATUS\s+(\d+)", (Path(tmp) / "model.lst").read_text())[-1]
        results = gp.Container(load_from=str(Path(tmp) / "model.gdx"))
        z = results["z"].toValue()
    return int(status), z


@functools.cache
def solve_py(name: str, **kwargs) -> tuple[gp.ModelStatus, float]:
    spec = importlib.util.spec_from_file_location(name, ROOT / "models" / name / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    model = module.main(**kwargs)
    return model.status, model.objective_value


@pytest.mark.parametrize("name", MODELS)
def test_gms(name):
    status, z = solve_gms(name)
    assert status in GOOD_GMS_STATUS
    assert z == approx(REFERENCE[name]["objective"])


@pytest.mark.parametrize("name", MODELS)
def test_py(name):
    status, z = solve_py(name)
    assert status in GOOD_PY_STATUS
    assert z == approx(REFERENCE[name]["objective"])


@pytest.mark.parametrize("name", MODELS)
def test_gms_and_py_agree(name):
    assert solve_gms(name)[1] == approx(solve_py(name)[1])


@pytest.mark.skipif(not os.environ.get("TSP_FULL"), reason="415-city TSP is slow and too big for the demo license; set TSP_FULL=1")
@pytest.mark.parametrize("solve", ["gms", "py"])
def test_tsp_full(solve):
    status, z = solve_gms("tsp", "--n=415") if solve == "gms" else solve_py("tsp", n=415)
    assert status in (GOOD_GMS_STATUS if solve == "gms" else GOOD_PY_STATUS)
    assert z == approx(REFERENCE["tsp_415"]["objective"])
