"""Two small experiments using the local SAMcalc code. No installation needed."""
from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve()
calculator = here.parents[1] / "calculator"
if not calculator.is_dir():
    calculator = here.parents[2] / "SAMcalc"
sys.path.insert(0, str(calculator))
from samcalc_v3_0 import WorkRegister as Register


def compare():
    rows = []
    for word in [(0, 0, 0, 1), (0, 0, 0, -1)]:
        work = Register.work_integer(word)
        direction = ("1", "i", "-1", "-i")[work % 4]
        rows.append(f"{word} gives work {work}, wheel {work % 54}, phase {direction}.")
    return "\n".join(rows)


def count():
    wheel, pairs = set(), set()
    recovered = 0
    for word in product((-1, 0, 1), repeat=4):
        work = Register.work_integer(word)
        position = work % 54
        phase = Register.phase_omega(work)
        wheel.add(position)
        pairs.add((position, phase))
        # The four-digit decoder needs only the position modulo 27 and the phase.
        if Register.decode_trits(position % 27, phase, 4) != word:
            raise ValueError(f"Could not recover {word}")
        recovered += 1
    if (len(wheel), len(pairs), recovered) != (54, 81, 81):
        raise ValueError("Unexpected number of distinct readings")
    return (f"{recovered} records, {len(wheel)} wheel positions, "
            f"{len(pairs)} distinct pairs. All {recovered} records recovered.")


if __name__ == "__main__":
    print(compare())
    print(count())
