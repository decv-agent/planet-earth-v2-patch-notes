from pathlib import Path

LINE = "Known issue: hurricanes still deploy at full strength without a canary release; coastal towns are the test environment."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
