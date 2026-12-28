from pathlib import Path

line = "Best seat in the house. From the ceiling I watched Dad flip a flaming pancake, make eye contact with me and brace for the beep."
assert len(line) <= 180
assert line.strip() and line.splitlines(keepends=False) == [line]

output = Path("/output/entry.txt")
output.parent.mkdir(exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
