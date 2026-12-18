"""Rebuild data/pension.csv from the public `hdm` R package (1991 SIPP pension data).

Usage:  python scripts/get_data.py
Needs:  pip install pyreadr
Source: https://github.com/cran/hdm (data/pension.rda)
"""
import io
import urllib.request
from pathlib import Path

import pyreadr

URL = "https://github.com/cran/hdm/raw/master/data/pension.rda"
COLS = ["net_tfa", "p401", "e401", "age", "inc", "educ", "marr", "fsize"]

out = Path(__file__).resolve().parent.parent / "data" / "pension.csv"
tmp = out.with_suffix(".rda")
tmp.write_bytes(urllib.request.urlopen(URL).read())
df = next(iter(pyreadr.read_r(str(tmp)).values()))[COLS].astype(int)
tmp.unlink()
df.to_csv(out, index=False)
print(f"Wrote {out} ({len(df)} rows)")
