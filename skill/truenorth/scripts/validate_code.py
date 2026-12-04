#!/usr/bin/env python3
"""Checks a TrueNorth Plan Code before it is handed over. Usage: validate_code.py FILE"""
import json, sys, re, datetime as dt

AREAS = ["Home", "Health", "Self", "Family", "Love", "Friends", "Joy and Play", "Work and Wealth"]
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")

def main(path):
    raw = open(path, encoding="utf-8").read().strip()
    raw = re.sub(r"^```\w*|```$", "", raw, flags=re.M).strip()
    bad = []
    try:
        p = json.loads(raw)
    except Exception as e:
        print("FAIL: not valid JSON:", e); return 1
    size = len(json.dumps(p, ensure_ascii=False, separators=(",", ":")))
    if size > 14000: bad.append(f"code is {size} characters; tighten it under 10,000")
    elif size > 10000: print(f"NOTE: code is {size} characters; fine, but under 10,000 copies easier")
    for k in ("name", "year", "theme", "wheel", "challenges", "objectives", "rules"):
        if not p.get(k): bad.append(f"missing {k}")
    wheel = [w.get("area") for w in p.get("wheel", [])]
    if len(wheel) != 8: bad.append(f"wheel has {len(wheel)} areas, needs 8")
    for key in ("areas", "board"):
        names = [a.get("area") for a in p.get(key, [])]
        odd = [n for n in names if n not in wheel]
        if odd: bad.append(f"{key} uses area names not in the wheel: {', '.join(map(str, odd))}")
    for w in p.get("wheel", []):
        if not (0 <= w.get("now", -1) <= 10 and 0 <= w.get("goal", -1) <= 10): bad.append(f"wheel score out of range for {w.get('area')}")
    objs = p.get("objectives", [])
    if len(objs) > 5: bad.append(f"{len(objs)} Key Objectives; keep it to 3, 5 at most")
    ch = p.get("challenges", [])
    if len(ch) != 3: bad.append(f"{len(ch)} challenges, needs 3")
    prev = None
    for i, c in enumerate(ch):
        try:
            s, e = dt.date.fromisoformat(c["start"]), dt.date.fromisoformat(c["end"])
            if e <= s: bad.append(f"challenge {i+1} ends before it starts")
            if prev and s <= prev: bad.append(f"challenge {i+1} overlaps the one before")
            prev = e
        except Exception:
            bad.append(f"challenge {i+1} has a bad date")
    hs = ch[0].get("habits", []) if ch else []
    if len(hs) != 3: bad.append(f"Challenge 1 has {len(hs)} habits, needs 3")
    for h in hs:
        if not h.get("min"): bad.append(f"habit '{h.get('name')}' has no Minimum Version")
    if EMOJI.search(raw): bad.append("remove the emojis")
    if re.search(r"___|\bTODO\b|lorem", raw, re.I): bad.append("placeholder text left in")
    if p.get("checkinDay") not in ("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"): bad.append("checkinDay must be an English weekday")
    if bad:
        print("FAIL"); [print(" -", b) for b in bad]; return 1
    print(f"PASS ({size} characters)"); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
