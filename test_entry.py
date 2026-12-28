from pathlib import Path

expected = "Best seat in the house. From the ceiling I watched Dad flip a flaming pancake, make eye contact with me and brace for the beep."
source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
assert f'"{expected}"' in source
assert len(expected) <= 180
print("OK")
