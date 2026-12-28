from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["average"] == [0, 0, 5, 2]
assert run([1], [0], 1, 2)["dropped"] == [0]
print("Checks passed")
