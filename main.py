from pathlib import Path

LINE = "Known issue: volcanoes still deploy magma to production without staging; nearby villages' rollback plan is to run."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
