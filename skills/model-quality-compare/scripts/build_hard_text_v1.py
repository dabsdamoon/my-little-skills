#!/usr/bin/env python3
"""Build hard-text-v1: 24 original cases whose expected answers are computed here.

Answers come from brute force, exact simulation or executing the shown program. K3
(kinship degrees) and G4(b) (an abstention) are derived by hand and must be checked
independently. Run from the skill directory (about 35 s):
python3 scripts/build_hard_text_v1.py assets/hard-text-v1.json
The committed asset must be byte-identical to this output.
"""
import contextlib
import io
import itertools
import json
import random
import sys
import warnings
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

CASES = []


def case(cid: str, category: str, prompt: str, expected) -> None:
    CASES.append({"id": cid, "category": category, "prompt": prompt, "expected": expected})


# ---------------------------------------------------------------- math

def m1() -> int:
    return sum(n for n in range(1, 100001) if (n * n + 1) % 1625 == 0)


def tilings(rows: int, cols: int, trominoes: bool = True) -> int:
    shapes = [((0, 0), (0, 1)), ((0, 0), (1, 0))]
    if trominoes:
        square = [(0, 0), (0, 1), (1, 0), (1, 1)]
        shapes += [tuple(c for c in square if c != gap) for gap in square]
    order = [(r, c) for c in range(cols) for r in range(rows)]
    index = {cell: i for i, cell in enumerate(order)}
    full = (1 << len(order)) - 1

    @lru_cache(maxsize=None)
    def fill(mask: int) -> int:
        if mask == full:
            return 1
        first = next(k for k in range(len(order)) if not mask >> k & 1)
        r0, c0 = order[first]
        total = 0
        for shape in shapes:
            ar, ac = min(shape, key=lambda p: (p[1], p[0]))
            cells = [(r0 + r - ar, c0 + c - ac) for r, c in shape]
            if all(0 <= r < rows and 0 <= c < cols for r, c in cells):
                bits = [index[cell] for cell in cells]
                if not any(mask >> b & 1 for b in bits):
                    total += fill(mask | sum(1 << b for b in bits))
        return total

    return fill(0)


def pattern_race(a: str, b: str) -> Fraction:
    # Absorbing Markov chain over the longest suffix that is a prefix of a or b.
    prefixes = sorted({p[:k] for p in (a, b) for k in range(len(p))}, key=len)
    state_of = {s: i for i, s in enumerate(prefixes)}

    def step(s: str, ch: str):
        t = s + ch
        if t.endswith(a):
            return "A"
        if t.endswith(b):
            return "B"
        for k in range(len(t), -1, -1):
            if t[len(t) - k:] in state_of:
                return t[len(t) - k:]

    n = len(prefixes)
    # p[s] = 1/2 * sum over ch of value(next)
    matrix = [[Fraction(0)] * (n + 1) for _ in range(n)]
    for s, i in state_of.items():
        matrix[i][i] += 1
        for ch in "HT":
            nxt = step(s, ch)
            if nxt == "A":
                matrix[i][n] += Fraction(1, 2)
            elif nxt != "B":
                matrix[i][state_of[nxt]] -= Fraction(1, 2)
    for col in range(n):
        pivot = next(r for r in range(col, n) if matrix[r][col] != 0)
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        for r in range(n):
            if r != col and matrix[r][col] != 0:
                factor = matrix[r][col] / matrix[col][col]
                matrix[r] = [x - factor * y for x, y in zip(matrix[r], matrix[col])]
    return matrix[state_of[""]][n] / matrix[state_of[""]][state_of[""]]


def conway(a: str, b: str) -> Fraction:
    def corr(x: str, y: str) -> int:
        return sum(2 ** (k - 1) for k in range(1, min(len(x), len(y)) + 1) if x[len(x) - k:] == y[:k])

    return Fraction(corr(b, b) - corr(b, a), corr(b, b) - corr(b, a) + corr(a, a) - corr(a, b))


def bracelets() -> int:
    beads = "RRRGGGBBBYYY"
    seen = set()
    count = 0
    for arrangement in set(itertools.permutations(beads)):
        if arrangement in seen:
            continue
        count += 1
        for k in range(12):
            rotated = arrangement[k:] + arrangement[:k]
            seen.add(rotated)
            seen.add(tuple(reversed(rotated)))
    return count


# ---------------------------------------------------------------- code

def run_program(source: str) -> str:
    buffer = io.StringIO()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        code = compile(source, "<case>", "exec")
    with contextlib.redirect_stdout(buffer):
        exec(code, {"__name__": "__main__"})
    return buffer.getvalue().rstrip("\n")


C1 = '''log = []
def f(n):
    try:
        if n % 3 == 0:
            raise ValueError(n)
        return n
    except ValueError as e:
        log.append(('E', e.args[0]))
        return -n
    finally:
        if n % 2 == 0:
            log.append(('F', n))
            return n * 10
total = sum(f(n) for n in range(1, 8))
print(total, log)'''

C2 = '''class Base:
    registry = []
    def __init_subclass__(cls, tag=None, **kw):
        super().__init_subclass__(**kw)
        Base.registry.append(tag or cls.__name__)
    def who(self):
        return 'B'
class A(Base, tag='a'):
    def who(self):
        return 'A' + super().who()
class C(Base):
    def who(self):
        return 'C' + super().who()
class D(A, C, tag='d'):
    def who(self):
        return 'D' + super().who()
class E(C, A):
    pass
print(D().who(), E().who(), Base.registry, [k.__name__ for k in E.__mro__])'''

C3 = '''vals = [round(2.5), round(3.5), round(-0.5), -7 // 2, -7 % 3, int(-3.9),
        round(0.125, 2), round(0.375, 2), round(2.675, 2), 2 ** -1,
        divmod(-11, 4), 0.1 + 0.2 == 0.3, 1e16 + 1 == 1e16]
print(vals)'''

C4 = '''import re
s = "aaa-bb_ccc--d"
r1 = re.sub(r'(\\w)\\1+', lambda m: m.group(1).upper() + str(len(m.group(0))), s)
r2 = re.split(r'(-+)', s)
r3 = s[::-3]
r4 = re.findall(r'a*?b|c+?', s)
print(r1, r2, r3, r4)'''


def code_prompt(source: str) -> str:
    return ("What does this Python program print to standard output when run with CPython 3.12 "
            "or later? Return the exact printed text as a single string, without the trailing "
            "newline.\n\n" + source)


# ---------------------------------------------------------------- simulation

def s1():
    x, seq = 7, []
    for i in range(15):
        x = (37 * x + i) % 101
        if x % 4 == 0:
            x ^= 5
        seq.append(x)
    return [sum(seq), x]


RULE110 = {"111": "0", "110": "1", "101": "1", "100": "0", "011": "1", "010": "1", "001": "1", "000": "0"}
S2_START = "0001001101011100"


def s2() -> str:
    cells = S2_START
    for _ in range(10):
        n = len(cells)
        cells = "".join(RULE110[cells[i - 1] + cells[i] + cells[(i + 1) % n]] for i in range(n))
    return cells


S3_EVENTS = [("deposit", 45000), ("withdraw", 180000), ("interest", None), ("withdraw", 160000),
             ("withdraw", 5000), ("withdraw", 2000), ("interest", None), ("reverse", 2),
             ("deposit", 2500), ("reverse", 4), ("reverse", 2), ("withdraw", 9999),
             ("interest", None), ("reverse", 7)]


def s3() -> int:
    balance = 120000
    effects = {}
    reversed_events = set()
    for number, (kind, value) in enumerate(S3_EVENTS, start=1):
        if kind == "deposit":
            balance += value
            effects[number] = value
        elif kind == "withdraw":
            if balance - value < 0:
                balance -= 3000
                effects[number] = -3000
            else:
                balance -= value
                effects[number] = -value
        elif kind == "interest":
            rate = Decimal("0.015") if balance > 0 else Decimal("0.04")
            amount = int((abs(balance) * rate).quantize(Decimal(1), rounding=ROUND_HALF_UP))
            balance += amount if balance > 0 else -amount if balance < 0 else 0
        elif kind == "reverse":
            if value in effects and value not in reversed_events:
                balance -= effects[value]
                reversed_events.add(value)
    return balance


def s3_prompt() -> str:
    lines = []
    for number, (kind, value) in enumerate(S3_EVENTS, start=1):
        if kind == "interest":
            lines.append(f"{number}. interest")
        elif kind == "reverse":
            lines.append(f"{number}. reverse #{value}")
        else:
            lines.append(f"{number}. {kind} {value:,}")
    return ("A wallet ledger in whole won starts at a balance of 120,000. Process the events in order.\n"
            "Rules: (R1) A withdrawal that would make the balance negative is rejected and a 3,000 fee "
            "is charged instead; the fee is always charged, even if it makes the balance negative. "
            "(R2) An interest event: if the balance is positive, add 1.5% of it; if negative, subtract "
            "4% of its absolute value; if zero, do nothing. Round each interest amount half up to a "
            "whole won. (R3) 'reverse #k' undoes the balance effect of event k: a deposit is removed, "
            "an accepted withdrawal is returned, and a rejected withdrawal's fee is refunded. A reverse "
            "that targets an interest event or an event that was already reversed does nothing. "
            "Reversals never recompute later interest.\nEvents:\n" + "\n".join(lines) +
            "\nReturn the final balance as an integer.")


def s4():
    people = list(range(1, 26))
    pos, k, eliminated = 0, 2, []
    while len(people) > 1:
        pos = (pos + k - 1) % len(people)
        eliminated.append(people.pop(pos))
        k += 1
    return [eliminated[9], people[0]]


# ---------------------------------------------------------------- logic

def latin_squares(n: int = 5):
    rows = list(itertools.permutations(range(1, n + 1)))
    squares = []

    def extend(chosen):
        if len(chosen) == n:
            squares.append(tuple(chosen))
            return
        for row in rows:
            if all(row[c] != prev[c] for prev in chosen for c in range(n)):
                extend(chosen + [row])

    extend([])
    return squares


def visible(line) -> int:
    tallest, count = 0, 0
    for h in line:
        if h > tallest:
            tallest, count = h, count + 1
    return count


def sky_clues(grid):
    cols = [tuple(row[c] for row in grid) for c in range(5)]
    return {"top": [visible(col) for col in cols], "bottom": [visible(col[::-1]) for col in cols],
            "left": [visible(row) for row in grid], "right": [visible(row[::-1]) for row in grid]}


def p1():
    squares = latin_squares()
    all_clues = [sky_clues(sq) for sq in squares]
    rng = random.Random(20261212)
    target = rng.randrange(len(squares))
    clues = {side: list(v) for side, v in all_clues[target].items()}
    slots = [(side, i) for side in ("top", "bottom", "left", "right") for i in range(5)]
    rng.shuffle(slots)

    def matches(candidate):
        return all(clues[s][i] == 0 or candidate[s][i] == clues[s][i] for s, i in slots)

    for side, i in slots:
        keep = clues[side][i]
        clues[side][i] = 0
        if sum(1 for c in all_clues if matches(c)) != 1:
            clues[side][i] = keep
    solutions = [squares[j] for j, c in enumerate(all_clues) if matches(c)]
    assert len(solutions) == 1
    answer = ["".join(map(str, row)) for row in solutions[0]]
    return clues, answer


def p2():
    names = "ABCDEF"
    statements = {
        "A": lambda v: sum(not v[x] for x in "BCD") == 2,
        "B": lambda v: v["A"] != v["F"],
        "C": lambda v: (not v["D"]) or (not v["E"]),
        "D": lambda v: sum(v.values()) % 2 == 1,
        "E": lambda v: (not v["C"]) or v["B"],
        "F": lambda v: v["A"] == (not v["E"]),
    }
    solutions = []
    for bits in itertools.product([True, False], repeat=6):
        v = dict(zip(names, bits))
        if all(statements[p](v) == v[p] for p in names):
            solutions.append(sorted(p for p in names if v[p]))
    assert len(solutions) == 1, solutions
    return solutions[0]


P3_TASKS = {"A": 3, "B": 3, "C": 6, "D": 6, "E": 6, "F": 3, "G": 5, "H": 5}
P3_PRED = {"B": "A", "D": "BC", "E": "C", "F": "E", "G": "BC", "H": "DEG"}


def best_makespan(durations, preds, workers):
    tasks = list(durations)
    best = [sum(durations.values())]

    def topo_orders(done, order):
        if len(order) == len(tasks):
            yield list(order)
            return
        for t in tasks:
            if t not in done and all(p in done for p in preds.get(t, "")):
                done.add(t)
                order.append(t)
                yield from topo_orders(done, order)
                order.pop()
                done.discard(t)

    for order in topo_orders(set(), []):
        for assignment in itertools.product(range(workers), repeat=len(order) - 1):
            assignment = (0,) + assignment
            free = [0] * workers
            finish = {}
            for t, w in zip(order, assignment):
                start = max([free[w]] + [finish[p] for p in preds.get(t, "")])
                finish[t] = free[w] = start + durations[t]
            best[0] = min(best[0], max(finish.values()))
    return best[0]


def critical_path(durations, preds):
    @lru_cache(maxsize=None)
    def done(t):
        return durations[t] + max([done(p) for p in preds.get(t, "")], default=0)

    return max(done(t) for t in durations)


def solve_words(addends, result):
    words = addends + [result]
    letters = sorted(set("".join(words)))
    leading = {w[0] for w in words}
    solutions = []
    for digits in itertools.permutations(range(10), len(letters)):
        m = dict(zip(letters, digits))
        if any(m[c] == 0 for c in leading):
            continue
        value = lambda w: int("".join(str(m[c]) for c in w))
        if sum(value(w) for w in addends) == value(result):
            solutions.append(value(result))
    return solutions


# ---------------------------------------------------------------- grounding

def g1() -> int:
    cents = lambda s: Decimal(s)
    total = Decimal(0)
    # 06-14 Tokyo: Amendment A active, Amendment B not yet.
    total += min(cents("82.40"), cents("75.00")) + min(cents("210.00"), cents("180.00"))
    total += cents("30.00") * Decimal("0.80")
    # 06-15 Tokyo: Amendment B active. Taxi 14:10 no receipt but <= 25.00; 23:10 no receipt > 25.00.
    total += min(cents("70.00"), cents("75.00")) + min(cents("175.00"), cents("180.00"))
    total += cents("20.00") * Decimal("0.70") + 0
    # 06-16 Osaka: meals without receipt above 25.00 pay 0; Amendment C not approved.
    total += 0 + min(cents("230.00"), cents("180.00"))
    return int(total * 100)


def g2() -> str:
    def utc(local: datetime, offset: int) -> datetime:
        return (local - timedelta(hours=offset)).replace(tzinfo=timezone.utc)

    def dst_offset(moment_utc: datetime, standard: int) -> int:
        start = utc(datetime(2026, 3, 8, 2, 0), standard)
        return standard + 1 if moment_utc >= start else standard

    arrive = utc(datetime(2026, 3, 8, 18, 40), 9) + timedelta(hours=10, minutes=35)
    ready = arrive + timedelta(hours=1, minutes=30)
    day = date(2026, 3, 8)
    while True:
        for hh, mm in ((11, 5), (12, 20), (13, 45)):
            local = datetime(day.year, day.month, day.day, hh, mm)
            guess = utc(local, -8)
            dep = utc(local, dst_offset(guess, -8))
            if dep >= ready:
                landing = dep + timedelta(hours=5, minutes=10)
                ny = landing + timedelta(hours=dst_offset(landing, -5))
                return ny.strftime("%Y-%m-%d %H:%M")
        day += timedelta(days=1)


WEEKDAYS = ["Ash", "Birch", "Cedar", "Dusk", "Elm", "Fern", "Gale"]


def veltrian_ordinal(year: int, month: int, day: int):
    """Return (all-days ordinal, regular-days ordinal) from year 1200 month 1 day 1."""
    total, regular = 0, 0
    for y in range(1200, year):
        regular += 364
        total += 364 + 1 + (1 if y % 6 == 0 else 0)
    offset = (month - 1) * 28 + (day - 1)
    return total + offset, regular + offset


def g3():
    _, regular = veltrian_ordinal(1217, 9, 17)
    start, _ = veltrian_ordinal(1211, 13, 20)
    end, _ = veltrian_ordinal(1214, 1, 3)
    return [WEEKDAYS[regular % 7], end - start]


def g4():
    t = lambda s: datetime.strptime(s, "%H:%M")
    return [int((t("10:47") - t("09:12")).seconds / 60), "NOT_IN_SOURCE",
            int((t("10:20") - t("09:31")).seconds / 60)]


# ---------------------------------------------------------------- korean

K1_TEXT = "닭볶음탕을 끓이던 할머니께서 갑자기 웃으셨고, 옆집 강아지는 짖지 않았지만 고양이는 앉은 채 꼼짝하지 않았다."
COMPOUND = {3, 5, 6, 9, 10, 11, 12, 13, 14, 15, 18}  # ㄳ ㄵ ㄶ ㄺ ㄻ ㄼ ㄽ ㄾ ㄿ ㅀ ㅄ


def k1():
    finals = [(ord(ch) - 0xAC00) % 28 for ch in K1_TEXT if 0xAC00 <= ord(ch) <= 0xD7A3]
    return [sum(1 for f in finals if f), sum(1 for f in finals if f in COMPOUND)]


def k2() -> int:
    share = (370_200_500 - 98_006_000) // 12
    return share - 27 * 45


def k4():
    names = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
    today = date(2026, 12, 12)
    assert today.weekday() == 5
    day100 = today + timedelta(days=99)
    day1000 = day100 + timedelta(days=999)
    fmt = lambda d: f"{d.isoformat()} {names[d.weekday()]}"
    return [fmt(day100), fmt(day1000)]


def build():
    case("M1", "math", "Find the sum of all positive integers n <= 100000 such that n^2 + 1 is divisible by 1625. Return an integer.", m1())
    assert tilings(3, 10, trominoes=False) == 571
    case("M2", "math", "In how many ways can a 3-by-10 rectangle of unit squares be tiled using 1x2 dominoes (placed horizontally or vertically) and L-trominoes (three unit squares forming an L inside a 2x2 square, in any of its 4 rotations)? Pieces of one type are indistinguishable, and any mix of the two types is allowed, including only one type. Return an integer.", tilings(3, 10))
    race = pattern_race("HHTTH", "TTHT")
    assert race == conway("HHTTH", "TTHT")
    case("M3", "math", "A fair coin is tossed repeatedly until either the consecutive run HHTTH or the consecutive run TTHT appears. What is the probability that HHTTH appears first? Return a reduced fraction as the string numerator/denominator.", f"{race.numerator}/{race.denominator}")
    case("M4", "math", "Twelve beads are threaded on a circular loop: exactly three beads each of four colors (red, green, blue, yellow). Beads of the same color are identical. Two arrangements are the same if one can be turned into the other by rotating the loop or flipping it over. How many distinct arrangements are there? Return an integer.", bracelets())

    for cid, source in (("C1", C1), ("C2", C2), ("C3", C3), ("C4", C4)):
        case(cid, "code-tracing", code_prompt(source), run_program(source))

    case("S1", "simulation", "Start with x = 7. For i = 0, 1, 2, ..., 14 in order: set x = (37*x + i) mod 101; then, if x is divisible by 4, replace x with x XOR 5 (bitwise exclusive or). Record x after each of the 15 steps. Return a JSON array [sum of the 15 recorded values, final x].", s1())
    table = ", ".join(f"{k}->{v}" for k, v in RULE110.items())
    case("S2", "simulation", f"A ring of 16 cells (cell 16 is the left neighbor of cell 1, and cell 1 is the right neighbor of cell 16) starts as {S2_START} (cell 1 first). Every step updates all cells at once from the pattern (left neighbor, cell, right neighbor) using this table: {table}. Return the state after 10 steps as a 16-character string of 0s and 1s, cell 1 first.", s2())
    case("S3", "simulation", s3_prompt(), s3())
    case("S4", "simulation", "25 people numbered 1 to 25 stand in a circle in increasing order. Counting starts at person 1, who is counted as 1. The person who receives count k is eliminated, where k = 2 for the first elimination and k increases by 1 after every elimination (2, 3, 4, ...). After each elimination, counting restarts at 1 with the next remaining person clockwise (increasing numbers, wrapping from 25 to 1). Return a JSON array [the number of the 10th person eliminated, the number of the last remaining person].", s4())

    clues, grid = p1()
    case("P1", "logic", "Skyscrapers puzzle on a 5x5 grid. Fill every cell with a height from 1 to 5 so that each row and each column contains each height exactly once. A clue outside the grid gives how many buildings are visible from that side along that row or column; a building is visible if it is taller than every building in front of it. A clue of 0 means no clue. "
         f"Top clues for columns 1-5, viewed from above: {clues['top']}. Bottom clues for columns 1-5, viewed from below: {clues['bottom']}. Left clues for rows 1-5, viewed from the left: {clues['left']}. Right clues for rows 1-5, viewed from the right: {clues['right']}. The solution is unique. Return a JSON array of 5 strings, row 1 (top) first, each string the 5 digits of that row from left to right.", grid)
    case("P2", "logic", "On an island, knights always tell the truth and knaves always lie. Six inhabitants A-F each make one statement. A: 'Exactly two of B, C and D are knaves.' B: 'A and F are of different types.' C: 'If D is a knight, then E is a knave.' D: 'The number of knights among the six of us is odd.' E: 'C is a knave or B is a knight.' F: 'A is a knight if and only if E is a knave.' Exactly one assignment is consistent. Return a JSON array of the knights' letters in alphabetical order.", p2())
    makespan = best_makespan(P3_TASKS, P3_PRED, 2)
    work_bound = -(-sum(P3_TASKS.values()) // 2)
    assert makespan > max(critical_path(P3_TASKS, P3_PRED), work_bound), (makespan, critical_path(P3_TASKS, P3_PRED), work_bound)
    tasks = ", ".join(f"{t} ({d} h)" for t, d in P3_TASKS.items())
    preds = "; ".join(f"{t} needs {', '.join(p)}" for t, p in P3_PRED.items())
    case("P3", "logic", f"Two identical workers must complete eight tasks: {tasks}. A task can start only after all of its prerequisites have finished: {preds}. Each worker does one task at a time, a task cannot be split or paused, and workers may wait idle. What is the minimum possible time until all tasks are finished? Return an integer number of hours.", makespan)
    words = solve_words(["LOGIC", "LOGIC"], "PUZZLE")
    assert len(words) == 1, words
    case("P4", "logic", "Solve the cryptarithm LOGIC + LOGIC = PUZZLE. Each letter stands for one digit, different letters stand for different digits, and no number starts with 0. The solution is unique. Return PUZZLE as an integer.", words[0])

    case("G1", "grounding", """Use only this document.
TRAVEL POLICY TP-7 (effective 2026-01-01)
S1. Meals are reimbursed at 100% up to a cap of 60.00 per travel day.
S2. Lodging is reimbursed up to 180.00 per night; the excess is not reimbursed.
S3. Taxi fares are reimbursed at 80%.
S4. A receipt is required for any single line item above 25.00; such an item without a receipt is reimbursed at 0. Items of 25.00 or less need no receipt.
Amendment A (effective 2026-04-01): for travel days in cities listed in Annex X, the S1 cap is 75.00. Other cities are unchanged.
Amendment B (effective 2026-06-15): S3 is replaced. A taxi trip that starts between 22:00 and 06:00 is reimbursed at 100%; any other taxi trip at 70%.
Amendment C (proposed 2026-05-20 for 2026-06-01, not approved): the S2 cap becomes 220.00.
Annex X: Seoul, Tokyo, Paris.
The policy version in force on a line item's date (the date at the start of its row) applies to that item.
CLAIM (one line item per row)
2026-06-14 Tokyo: meals 82.40 (receipt); lodging 210.00 (receipt); taxi starting 23:30, 30.00 (receipt).
2026-06-15 Tokyo: meals 70.00 (receipt); lodging 175.00 (receipt); taxi starting 14:10, 20.00 (no receipt); taxi starting 23:10, 40.00 (no receipt).
2026-06-16 Osaka: meals 58.00 (no receipt); lodging 230.00 (receipt).
What is the total reimbursement for this claim? Return an integer number of cents (for example 12.34 is 1234).""", g1())
    case("G2", "grounding", """Use only this itinerary. Leg 1 departs Seoul at 2026-03-08 18:40 Seoul time (UTC+9, no daylight saving time) and lands in Vancouver after a flight time of 10 h 35 min. Vancouver uses UTC-8 standard time and UTC-7 daylight time; daylight time began on 2026-03-08 at 02:00 local standard time. The minimum connection time in Vancouver is 1 h 30 min after landing. Leg 2 flights from Vancouver to New York depart every day at 11:05, 12:20 and 13:45 Vancouver local time, with a flight time of 5 h 10 min. New York uses UTC-5 standard time and UTC-4 daylight time; daylight time began on 2026-03-08 at 02:00 local standard time. The passenger takes the earliest leg-2 flight that departs at or after the end of the minimum connection time. At what New York local date and time does the passenger land? Return a string formatted YYYY-MM-DD HH:MM.""", g2())
    case("G3", "grounding", """Use only this description of a fictional calendar. A Veltrian year has 13 months of 28 days, numbered 1-13. After day 28 of month 13 comes Null Day. In years divisible by 6, Null Day is followed by one more day, Leap Null. Null Day and Leap Null belong to no month and no week: the weekday cycle Ash, Birch, Cedar, Dusk, Elm, Fern, Gale (then Ash again) skips them, so the next regular day continues the cycle from the last regular day. Year 1200, month 1, day 1 was an Ash day. (a) What weekday is year 1217, month 9, day 17? (b) Counting Null Days and Leap Nulls as days, how many days must be added to year 1211, month 13, day 20 to reach year 1214, month 1, day 3? Return a JSON array [weekday name, integer].""", g3())
    case("G4", "grounding", """Use only this report. Incident INC-4471: At 09:12 KST the primary database host db-a lost its storage volume. Automatic failover promoted the replica db-b at 09:31, but the application connection pools kept pointing at db-a until they were restarted at 10:20. The pager alert fired at 09:14 and was escalated to the secondary on-call engineer at 09:29 because it had not been acknowledged by then. Full service was restored at 10:47. The customer-facing error rate peaked at 38% at 10:05. Questions: (a) minutes from the storage loss to full restoration; (b) the time at which the primary on-call engineer acknowledged the page, as HH:MM, or the string NOT_IN_SOURCE if the report does not state it; (c) minutes from the failover promotion to the connection pool restart. Return a JSON array [a, b, c].""", g4())

    case("K1", "korean", f"다음 문장을 보세요: \"{K1_TEXT}\" 문장부호와 띄어쓰기를 제외한 한글 음절 가운데 (가) 받침이 있는 음절의 수와 (나) 겹받침이 있는 음절의 수를 세세요. 겹받침은 서로 다른 두 자음으로 된 받침(ㄳ ㄵ ㄶ ㄺ ㄻ ㄼ ㄽ ㄾ ㄿ ㅀ ㅄ)만 셉니다. ㄲ과 ㅆ은 겹받침이 아닙니다. JSON 배열 [가, 나]로 반환하세요.", k1())
    case("K2", "korean", "삼억 칠천이십만 오백 원에서 구천팔백만 육천 원을 뺀 금액을 열두 명이 똑같이 나눕니다. 한 사람 몫(원 미만은 버림)에서 다시 스물일곱 상자에 상자당 마흔다섯 원씩 든 비용을 뺀 금액은 몇 원입니까? 정수로 반환하세요.", k2())
    case("K3", "korean", "촌수는 나와 상대의 가장 가까운 공통 조상까지 올라간 세대 수와 그 조상에서 상대까지 내려온 세대 수를 더해 셉니다. 나와 다음 세 사람의 촌수를 구하세요. (가) 외할머니의 남동생의 손녀의 아들 (나) 고모의 손자 (다) 어머니의 외사촌 오빠의 딸. 모든 관계는 혈연이며 이복·이부 관계는 없습니다. JSON 정수 배열 [가, 나, 다]로 반환하세요.", [7, 5, 6])
    case("K4", "korean", "오늘은 2026년 12월 12일 토요일입니다. 오늘을 1일째로 세어 100일째 되는 날을 구하고, 그 100일째 되는 날을 다시 1일째로 세어 1000일째 되는 날을 구하세요. 각각 'YYYY-MM-DD 요일' 형식(예: 2026-12-12 토요일)의 문자열로 JSON 배열 [100일째, 1000일째]에 담아 반환하세요.", k4())
    return {"name": "original-hard-text-v1",
            "provenance": "Original cases written for this comparison; answers computed by build_suite.py "
                          "(brute force, exact simulation or program execution). Not sampled from or scored "
                          "as any named public benchmark.",
            "cases": CASES}


if __name__ == "__main__":
    suite = build()
    assert len(CASES) == 24 and len({c["id"] for c in CASES}) == 24
    Path(sys.argv[1]).write_text(json.dumps(suite, ensure_ascii=False, indent=2) + "\n")
    for c in CASES:
        print(c["id"], json.dumps(c["expected"], ensure_ascii=False))
