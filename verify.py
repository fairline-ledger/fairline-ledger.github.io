#!/usr/bin/env python3
"""Check the Fairline Ledger. Needs only Python 3.8 or newer: python3 verify.py"""
import glob
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


rows = [r for p in sorted(glob.glob(os.path.join(HERE, "ledger", "*.jsonl"))) for r in load(p)]
bad, prev = [], "0" * 64
for i, r in enumerate(rows, 1):
    body = {k: v for k, v in r.items() if k not in ("prev", "link")}
    if r["row"] != i or r["prev"] != prev or r["link"] != sha(prev + canon(body)):
        bad.append("line %d: the chain is broken" % i)
    prev = r["link"]

seal, opened, close, fix = ({r["no"]: r for r in rows if r["type"] == k} for k in ("seal", "open", "close", "fix"))
rule = next((r["rule"] for r in reversed(rows) if r["type"] in ("start", "seal")), None)
hits, need, n, edge = 0, 0.0, 0, []
for no, o in sorted(opened.items()):
    c = o["content"]
    if no not in seal or sha(canon(c) + "|" + o["salt"]) != seal[no]["seal"]:
        bad.append("signal %d: the content does not match its fingerprint" % no)
        continue
    if seal[no]["at"] >= c["kickoff"]:
        bad.append("signal %d: sealed after kick-off" % no)
    result = fix.get(no, o)["result"]
    if o["counted"] and result in ("won", "lost") and seal[no]["rule"] == rule:
        n, hits, need = n + 1, hits + (result == "won"), need + 1 / c["price"]
        if no in close:
            edge.append(close[no]["edge"])

print("lines %d, sealed %d, opened %d, waiting %d, missed days %d" % (len(rows), len(seal), len(opened), len(seal) - len(opened), sum(r["type"] == "gap" for r in rows)))
print("counted %d: hits %d, needed to break even %.1f" % (n, hits, need))
if edge:
    print("against the closing price: %+.1f%% on average (%d checked)" % (100 * sum(edge) / len(edge), len(edge)))
wait = [str(no) for no in sorted(seal) if no not in opened]
if wait:
    print("not opened yet: " + ", ".join(wait))

old = os.path.join(HERE, "archive", "2026-autumn.jsonl")
if os.path.exists(old):
    r = load(old)
    a, b = {x["seq"]: x["hash"] for x in r if x["kind"] == "seal"}, [x for x in r if x["kind"] == "reveal"]
    wrong = [x["seq"] for x in b if sha(canon(x["content"]) + "|" + x["nonce"]) != a.get(x["seq"])]
    print("earlier trial: sealed %d, opened %d, hits %d, fingerprints %s" % (len(a), len(b), sum(x["result"]["status"] == "WIN" for x in b), "all match" if not wrong else "do not match: %s" % wrong))

print("\n".join(bad) if bad else "Everything matches.")
raise SystemExit(1 if bad else 0)
