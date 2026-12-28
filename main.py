"""Align noisy event markers and average baseline-corrected signal windows."""

import json
import sys
from pathlib import Path


def run(signal, markers, before, after):
    if before < 1 or after < 1:
        raise ValueError("Both window lengths must be positive")
    epochs, dropped = [], []
    for t in markers:
        if t < before or t + after > len(signal):
            dropped.append(t)
            continue
        window = signal[t-before:t+after]
        baseline = sum(window[:before]) / before
        epochs.append([x - baseline for x in window])
    return dict(average=[sum(col)/len(col) for col in zip(*epochs)],
                accepted=len(epochs), dropped=dropped)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
