# Builds data.js for the app from bank.py and content.py, and audits every answer key.
# Exits non-zero on any fault, so it can gate a push.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from bank import UNITS, Q, SKILLS
import units_bio, units_chem, units_phys
import content as _c
for _m in (units_bio, units_chem, units_phys):
    UNITS = UNITS + _m.UNITS; Q.update(_m.Q); SKILLS = SKILLS + _m.SKILLS
    _c.KEYWORDS.update(_m.KEYWORDS); _c.DIAG.update(_m.DIAG); _c.SAQ.update(_m.SAQ); _c.SIX.update(_m.SIX)
UNITS = sorted(UNITS, key=lambda u: [int(x) for x in u[0].split(".")])
from content import KEYWORDS, DIAG, SAQ, SIX, LEVELS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = re.compile(r"\d|calculat|investigat|student|graph|apparatus|experiment|measure|punnett|ratio|\brf\b|equation|balance|test for|test a gas", re.I)
TOPICS = {  # sub-topic names, from the 8464 spec headings
 "4.6.1": "Reproduction and inheritance", "4.6.2": "Variation, evolution, breeding and GM", "4.6.3": "Fossils, extinction and resistant bacteria", "4.6.4": "Classification",
 "5.6.1": "Rate of reaction", "5.6.2": "Reversible reactions and equilibrium",
 "5.7.1": "Crude oil, alkanes, fractions and cracking",
 "5.8.1": "Purity, formulations and chromatography", "5.8.2": "Tests for gases",
 "5.9.1": "The atmosphere, then and now", "5.9.2": "Greenhouse gases and climate change", "5.9.3": "Atmospheric pollutants",
 "5.10.1": "Resources, potable water and waste water", "5.10.2": "Life cycle assessment and recycling",
 "6.6.1": "Wave properties and wave speed", "6.6.2": "Electromagnetic waves",
 "6.7.1": "Magnets and magnetic fields", "6.7.2": "Electromagnetism",
}
faults, review = [], []

TOPICS.update(units_bio.TOPICS); TOPICS.update(units_chem.TOPICS); TOPICS.update(units_phys.TOPICS)

def check_mcq(where, q, a, wrong, ex):
    opts = [a] + list(wrong)
    if len(wrong) != 3: faults.append(f"{where}: needs 3 wrong answers")
    if len(set(o.strip() for o in opts)) != len(opts): faults.append(f"{where}: duplicate options")
    if not ex.strip(): faults.append(f"{where}: no explanation")
    if any(not o.strip() for o in opts): faults.append(f"{where}: empty option")
    if len(a) > 1.6 * max(len(w) for w in wrong) and len(a) > 25: review.append(f"{where}: keyed answer much longer than the others: {a}")

SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹ₙ₊₋", "01234567890123456789n+-")
def norm(t):
    return " " + re.sub(r"\s+", " ", t.translate(SUB).lower().replace("×", "x").replace("÷", "/")) + " "
def has(ans, tok):
    tok = norm(tok).strip()
    if re.fullmatch(r"[\d./ ]+", tok):
        return re.search(r"(?<![\w.])" + re.escape(tok) + r"(?![\d]|\.\d)", ans) is not None
    return tok in ans
def point_met(answer, groups):
    a = norm(answer)
    return any(all(has(a, w) for w in g) for g in groups)

def topic_of(spec):
    parts = spec.split(".")
    return ".".join(parts[:3])

data = {"units": [], "levels": [{"lo": lo, "hi": hi, "text": t} for lo, hi, t in LEVELS]}
seen_stems = set()
for code, subj, name in UNITS:
    u = {"code": code, "subject": subj, "name": name, "mcq": [], "keywords": [], "diag": [], "saq": [], "six": [], "topics": []}
    for i, (spec, q, a, wrong, ex) in enumerate(Q[code]):
        where = f"{code} mcq {i+1}"
        if not spec.startswith(code + "."): faults.append(f"{where}: spec {spec} is not in unit {code}")
        if q in seen_stems: faults.append(f"{where}: repeated question")
        seen_stems.add(q)
        check_mcq(where, q, a, wrong, ex)
        t = topic_of(spec)
        if t not in TOPICS: faults.append(f"{where}: unknown topic {t}")
        u["mcq"].append({"id": f"{code}-m{i+1}", "spec": spec, "topic": t, "skill": any(q.startswith(p) for p in SKILLS), "q": q, "a": a, "w": list(wrong), "ex": ex})
    u["topics"] = [{"code": t, "name": TOPICS[t], "n": sum(1 for m in u["mcq"] if m["topic"] == t)} for t in sorted({m["topic"] for m in u["mcq"]}, key=lambda s: [int(x) for x in s.split(".")])]
    for t in u["topics"]:
        if t["n"] < 4: faults.append(f"{code}: topic {t['code']} has only {t['n']} questions")
    u["keywords"] = [{"w": w, "d": d} for w, d in KEYWORDS[code]]
    for i, (q, a, wrong, ex) in enumerate(DIAG[code]):
        check_mcq(f"{code} diag {i+1}", q, a, wrong, ex)
        u["diag"].append({"id": f"{code}-d{i+1}", "q": q, "a": a, "w": list(wrong), "ex": ex})
    for i, (q, marks, points, model) in enumerate(SAQ[code]):
        where = f"{code} saq {i+1}"
        if marks != len(points): faults.append(f"{where}: {marks} marks but {len(points)} mark points")
        if not model.strip(): faults.append(f"{where}: no model answer")
        for p, groups in points:
            if not groups or any(not g for g in groups): faults.append(f"{where}: empty keyword group")
        # The model answer must earn full marks from its own keywords, or the marking is broken.
        got = sum(1 for p, groups in points if point_met(model, groups))
        if got != marks: faults.append(f"{where}: model answer only scores {got}/{marks} on its own keywords")
        u["saq"].append({"id": f"{code}-s{i+1}", "q": q, "marks": marks, "points": [{"p": p, "k": g} for p, g in points], "model": model})
    for i, (q, pts, model, spec) in enumerate(SIX[code]):
        if len(pts) < 6: faults.append(f"{code} six {i+1}: fewer than 6 indicative points")
        u["six"].append({"id": f"{code}-x{i+1}", "q": q, "points": pts, "model": model, "spec": spec})
    data["units"].append(u)

used = {p for p in SKILLS if any(m["q"].startswith(p) for u in data["units"] for m in u["mcq"])}
for p in SKILLS:
    if p not in used: faults.append(f"skill tag matches nothing: {p}")

out = "window.APP_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n"
open(os.path.join(ROOT, "data.js"), "w").write(out)
n = {k: sum(len(u[k]) for u in data["units"]) for k in ("mcq", "keywords", "diag", "saq", "six")}
print("built data.js:", n, "skills:", sum(m["skill"] for u in data["units"] for m in u["mcq"]))
for r in review: print("REVIEW", r)
for f in faults: print("FAULT", f)
# Wrong or half answers must NOT get full marks: proves the matcher is not too generous.
NEG = [("5.6 saq 1", "cm3/s", 0), ("5.6 saq 1", "3", 1), ("6.6 saq 1", "100", 1), ("6.6 saq 1", "100 m/s", 2), ("5.6 saq 1", "45/15 = 15 cm3/s", 1), ("4.6 saq 4", "1 in 2", 0), ("6.6 saq 3", "0.25 Hz", 1),
       ("5.8 saq 1", "0.33", 0), ("6.6 saq 1", "29 m/s", 1), ("6.7 saq 2", "iron", 1), ("5.9 saq 5", "flooding", 1)]
for where, ans, want in NEG:
    code, _, n = where.split(); n = int(n)
    q = next(u for u in data["units"] if u["code"] == code)["saq"][n - 1]
    got = sum(1 for p in q["points"] if point_met(ans, p["k"]))
    if got > want or (want == 2 and got != 2): faults.append(f"matcher wrong on {where}: '{ans}' scored {got}, expected at most {want}")
sys.exit(1 if faults else 0)
