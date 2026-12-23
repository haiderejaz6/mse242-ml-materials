"""The course's band gaps (matbench_expt_gap, 4,604 compounds) as a feature table. Non-zero gaps are measured; most 0 eV entries come from DFT.

Same recipe as the week 3 notebook: 132 Magpie features per formula. Set GAP_CSV to a local
two-column CSV (formula, gap) if matminer cannot download the dataset. The table is cached
in _cache/ (gitignored), so only the first build is slow.
"""
import os
import pathlib

import pandas as pd

CACHE = pathlib.Path(__file__).resolve().parent / "_cache" / "expt_gap_magpie.pkl"


def load():
    """Returns (X, y, anion): features, listed gap in eV, most electronegative element."""
    if not CACHE.exists():
        from matminer.featurizers.composition import ElementProperty
        from pymatgen.core import Composition
        if os.environ.get("GAP_CSV"):
            raw = pd.read_csv(os.environ["GAP_CSV"])
        else:
            from matminer.datasets import load_dataset
            raw = load_dataset("matbench_expt_gap")
        raw = raw.set_axis(["formula", "gap"], axis=1)
        comps = [Composition(f) for f in raw["formula"]]
        ep = ElementProperty.from_preset("magpie", impute_nan=True)
        df = pd.DataFrame([ep.featurize(c) for c in comps],
                          columns=[n.replace("MagpieData ", "") for n in ep.feature_labels()])
        df["gap"] = raw["gap"].to_numpy()
        df["anion"] = [max(c.elements, key=lambda e: e.X).symbol for c in comps]
        CACHE.parent.mkdir(exist_ok=True)
        df.to_pickle(CACHE)
    df = pd.read_pickle(CACHE)
    return df.drop(columns=["gap", "anion"]), df["gap"], df["anion"]
