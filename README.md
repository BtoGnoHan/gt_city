# gt_city

Original single-player open-world action-adventure game built with Python 3.14
and Panda3D 1.10.16. Status: early development (Phase 1).

## Setup (Ubuntu)
    /usr/bin/python3.14 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e ".[dev]"

## Checks
    pytest -q
    ruff check .
    mypy

## Run
    python -m gt_city
    scripts/run_nvidia.sh python -m gt_city   # on the NVIDIA GPU

Documentation: see docs/.
