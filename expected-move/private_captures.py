"""Copy the nightly cloud captures into a build folder for build.py.

    python3 expected-move/private_captures.py <gex-weekly-pipeline clone> <empty folder>
    EM_DATA=<folder> EM_OUT=page.html python3 expected-move/build.py

The captures are private TradeEcho data: never commit the folder to this repo.
Prints the newest capture date, the next session, and the sessions missing from
the last 12, as JSON.
"""
import datetime as dt
import glob
import gzip
import json
import os
import sys

from build import HOLIDAYS

KEEP = ("SPX", "SPY", "QQQ")


def session(d):
    return d.weekday() < 5 and d.isoformat() not in HOLIDAYS


def main(repo, out):
    os.makedirs(out, exist_ok=True)
    caps = {}
    for p in glob.glob(os.path.join(repo, "data/capture-cloud/te_capture_*.json.gz")):
        caps[os.path.basename(p)[11:21]] = lambda p=p: json.load(gzip.open(p))["de"]
    for p in glob.glob(os.path.join(repo, "data/dealer-edge/_de_full_*.json")):
        caps[os.path.basename(p)[9:19]] = lambda p=p: json.load(open(p))
    for day, read in sorted(caps.items()):
        j = read()
        rows = [{k: v for k, v in r.items() if k != "ks"}
                for r in (j if isinstance(j, list) else j["rows"]) if r["t"] in KEEP]
        if len(rows) < 3:
            continue
        nxt = dt.date.fromisoformat(day) + dt.timedelta(days=1)
        while not session(nxt):
            nxt += dt.timedelta(days=1)
        # worked out here: the capture's own week end can carry the wrong year
        fri = nxt + dt.timedelta(days=4 - nxt.weekday())
        json.dump({"week": [nxt.isoformat(), fri.isoformat()], "rows": rows},
                  open(os.path.join(out, "dealer-edge-%s.json" % day), "w"))
        last = (day, nxt, {r["t"] for r in rows})
    have, d, missing, seen = set(caps), dt.date.fromisoformat(last[0]), [], 0
    while seen < 12:
        if session(d):
            seen += 1
            if d.isoformat() not in have:
                missing.append(d.isoformat())
        d -= dt.timedelta(days=1)
    monday = last[1] - dt.timedelta(days=last[1].weekday())
    print(json.dumps({"capture": last[0], "next_session": last[1].isoformat(),
                      "title": "Weekly Expected Move " + monday.strftime("%-d %b"),
                      "missing_recent": missing}))


if __name__ == "__main__":
    main(*sys.argv[1:3])
