from pathlib import Path

LINE = "Regression: heat now stays past 2 a.m.; your bedroom has been reclassified as a sauna with a bed in it."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
