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
def solve_gms(name: str) -> tuple[int, float]:
    gams = Path(os.environ.get("GAMS_SYSDIR", gamspy_base.directory)) / "gams"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([str(gams), str(ROOT / "models" / name / f"{name}.gms"),
                        "lo=0", "o=model.lst", "gdx=model.gdx"], cwd=tmp, check=True)
        status = re.search(r"\*\*\*\* MODEL STATUS\s+(\d+)", (Path(tmp) / "model.lst").read_text())
        results = gp.Container(load_from=str(Path(tmp) / "model.gdx"))
        z = results["z"].toValue()
    return int(status.group(1)), z


@functools.cache
def solve_py(name: str) -> tuple[gp.ModelStatus, float]:
    spec = importlib.util.spec_from_file_location(name, ROOT / "models" / name / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    model = module.main()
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
