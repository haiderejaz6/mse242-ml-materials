"""Matbench steels: yield strength of 312 maraging-type steels, composition in weight percent.

Set STEELS_CSV to a local two-column CSV (composition, yield strength) if matminer cannot
download matbench_steels.
"""
import os
import re

import pandas as pd

MASS = dict(Fe=55.845, C=12.011, Mn=54.938, Si=28.085, Cr=51.996, Ni=58.693, Mo=95.95, V=50.942, N=14.007,
            Nb=92.906, Co=58.933, W=183.84, Al=26.982, Ti=47.867)


def load():
    """Returns (X, y): weight percent of 14 elements, yield strength in MPa."""
    if os.environ.get("STEELS_CSV"):
        raw = pd.read_csv(os.environ["STEELS_CSV"])
    else:
        from matminer.datasets import load_dataset
        raw = load_dataset("matbench_steels")
    raw = raw.set_axis(["composition", "strength"], axis=1)
    atoms = pd.DataFrame([{el: float(n) for el, n in re.findall(r"([A-Z][a-z]?)([0-9.]+)", s)}
                          for s in raw["composition"]]).fillna(0)[list(MASS)]
    mass = atoms * pd.Series(MASS)
    return (100 * mass.div(mass.sum(axis=1), axis=0)).round(3), raw["strength"]
