import os
from pathlib import Path

ENTRY = """Santal-inspired kitchen perfume — 100 g batch, 17% concentrate
Weigh oils/accords into clean glass (0.01 g scale), base first:
sandalwood 6.0 g, cedarwood 2.5 g, ambroxan 2.0 g, papyrus accord 1.5 g, leather accord 1.0 g, iris (orris) 1.8 g, violet 1.2 g, cardamom 1.0 g = 17.0 g concentrate.
Stir 2 min, add 83.0 g perfumer's alcohol (96% ethanol) slowly while swirling, cap at once. Total 100.0 g. Creamy sandalwood-iris leads, cardamom sparkles, violet softens, cedar-papyrus-leather-ambrox give the dry woody trail.
Maceration/curing: seal, keep dark and cool 21 days; shake gently daily week one, then rest. Chill 2 hours, paper-filter only if cloudy, bottle, rest 48 hours before wearing; deepens over 2 more weeks.
Safety: patch-test one spray inside the elbow, wait 24 hours; do not use if itching, redness or burning occurs. Avoid eyes, broken skin, flames, children. Obey each supplier's IFRA skin limit: if lower, cut that oil, top up with alcohol. Inspired-by, not the original."""

assert 1 <= len(ENTRY) <= 1000
for word in ["sandalwood", "cardamom", "iris", "violet", "ambrox", "leather", "papyrus", "cedar"]:
    assert word in ENTRY, word
assert "21 days" in ENTRY
assert "patch-test" in ENTRY
assert 6.0 + 2.5 + 2.0 + 1.5 + 1.0 + 1.8 + 1.2 + 1.0 + 83.0 == 100.0

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
