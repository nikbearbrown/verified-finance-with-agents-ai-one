"""Local synthetic model checks; never an approval."""
import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent.parent / "data"
controls = json.loads((root / "independent-controls.json").read_text())
begin, end = date(2026,5,1), date(2026,6,1)
threshold = 105000

def read(name):
    with (root / name).open(newline="") as file:
        return list(csv.DictReader(file))

def event(r):
    return (r["origin"],r["account"],r["event_id"])

def summarize(rows, basis="value_date", stop=end):
    rows = [r for r in rows if r["cleared"] == "yes"
            and begin <= date.fromisoformat(r[basis]) < stop]
    close = controls["opening"].copy()
    assert len({r["row_id"] for r in rows}) == len(rows)
    gross_in = gross_out = 0
    for r in rows:
        assert r["currency"] == "USD"
        amt = int(r["usd"])
        close[r["account"]] += amt
        if r["account"] == "operating":
            gross_in += max(0, amt)
            gross_out += max(0, -amt)
    pair = [r for r in rows if r["transfer"] == controls["expected_transfer"]]
    paired = (len(pair) == 2 and {r["account"] for r in pair} == set(close)
              and sum(int(r["usd"]) for r in pair) == 0
              and len({r["value_date"] for r in pair}) == 1)
    return close,(gross_in,gross_out),paired,Counter(map(event,rows)),[r["row_id"] for r in rows]

base = read("bank-export.csv")
expected = controls["closing"]
good = summarize(base)
assert good[:3] == (expected,(46000,50000),True)
assert good[3] == Counter(map(tuple,controls["base"]["event_keys"]))
assert good[4] == ["R1","P1","X1","X2"]
wrong = summarize(base,"posting_date")
assert wrong[0] == {"operating":112000,"reserve":16000}
assert sum(wrong[0].values()) == sum(good[0].values()) == 128000
assert wrong[2] is False and wrong[4] == ["R1","P1"]
over = summarize(base,"posting_date",date(2026,6,2))
assert over[0] == {"operating":107000,"reserve":28000} and "J1" in over[4]
missing = summarize([r for r in base if r["row_id"] != "X2"])
assert missing[0] == {"operating":100000,"reserve":16000} and not missing[2]
assert sum(missing[0].values()) == 116000
reexport = read("defective-re-export.csv")
clean_control = summarize([r for r in reexport if not r["row_id"].endswith("-copy")])
bad = summarize(reexport)
spec = controls["extended"]
assert clean_control[:3] == (expected,tuple(spec["operating_gross"]),True)
assert clean_control[3] == Counter(map(tuple,spec["event_keys"]))
assert bad[:3] == (expected,(62000,66000),True)
duplicates = bad[3] - Counter(map(tuple,spec["event_keys"]))
assert {k[2]:n for k,n in duplicates.items()} == {"B804":1,"B805":1}
assert [x[0]["operating"]-threshold for x in (good,wrong,over,missing,clean_control,bad)] == [-5000,7000,2000,-5000,-5000,-5000]
print("Base, wrong-date, overextended, missing-leg and duplicate controls passed.")
print("Duplicate mutant preserves balances and Hold, but gross flows and source identities fail.")

