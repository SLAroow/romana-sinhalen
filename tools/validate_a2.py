#!/usr/bin/env python3
"""Validate A2 PR Gate checklist in index.html against DESIGN_RULES.md.
Scans only the A2CHECK-V9 block (new code): tokens only, legacy CSS elsewhere
is out of scope; tagged token-exceptions (line-height diacritics) allowed."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "index.html").read_text(encoding="utf-8")
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok: fails.append(name)

start = s.find("A2CHECK-V9"); end = s.find('<style id="QA-V6">', start)
check("block found", start != -1 and end != -1)
b = s[start:end] if start != -1 and end != -1 else ""

EXPECTED = [
 ("l1","Listening","Personal introductions & family"),("l2","Listening","Numbers, prices, dates & time"),
 ("l3","Listening","Announcements & directions"),("l4","Listening","Workplace & housing"),
 ("l5","Listening","Doctor, pharmacy & emergency"),
 ("r1","Reading","Signs, notices & opening hours"),("r2","Reading","SMS & emails"),
 ("r3","Reading","Menus, receipts & ads"),("r4","Reading","Basic forms & CNP"),
 ("r5","Reading","Short stories & daily routine"),
 ("s1","Speaking","Introduce yourself & your job"),("s2","Speaking","Order, shop & ask prices"),
 ("s3","Speaking","Directions & transport"),("s4","Speaking","Appointments & problems"),
 ("s5","Speaking","Past weekend & future plans"),
 ("w1","Writing","Personal information forms"),("w2","Writing","SMS messages"),
 ("w3","Writing","Simple email / request"),("w4","Writing","Home, family & routine (5–8 sentences)"),
 ("w5","Writing","A2 mock writing check")]
found = re.findall(r"\{id:'([lrsw]\d)',skill:'(\w+)',icon:'[^']*',title:'([^']*)'", b)
check("exact 20 ids/categories/titles in order", found == EXPECTED, f"found {len(found)}")
check("track A2_PR_GATE", "A2_TRACK='A2_PR_GATE'" in b)
check("hasAudio Listening/Speaking only",
      "c.hasAudio=(c.skill==='Listening'||c.skill==='Speaking')" in b and "if(!c.hasAudio)return" in b)
card = b.split("function a2CheckSheet")[0]
check("card title + 1 badge, no subline", "<small>" not in card and card.count("lvbadge") >= 1)
check("subline/note in sheet", "esc(c.sub)" in b and "esc(c.note)" in b)
check("sub array normalized", "Array.isArray(c.sub)" in b)
check("completed persisted by id, migration, no reset",
      "S.a2check[c.id]" in b and "S.a2check[i]" in b and "S.a2check={}" not in b)
check("progress 20=100 independent", "a2CheckStats" in b and "/20" in b)
check("audio play/repeat/0.75 slow + aria-pressed",
      all(x in b for x in ["ckPlay","ckRepeat","ckSlow","0.75","aria-pressed"]))
check("skeleton/empty/error states",
      all(x in b for x in ["checkskel","aria-busy","class=\"empty\"","errbox"]))
# tokens: no hardcoded colors/spacing in new block; line-height exception must be tagged
check("no hex colors in new code", not re.findall(r"#[0-9a-fA-F]{3,8}\b", b))
check("no px spacing in new code", not re.findall(r"\d+px", b))
check("uses theme tokens", all(t in b for t in ["var(--tap)","var(--sp-","var(--c-","var(--r)"]))
check("line-height exception tagged", "token-exception: line-height" in b)
check("diacritics wrap rules", "line-height:1.55" in b and "overflow-wrap:anywhere" in b)
check("touch target token min-height", "min-height:var(--tap)" in b)
print(f"\n{'ALL PASS' if not fails else 'FAILURES: '+', '.join(fails)}")
sys.exit(1 if fails else 0)
