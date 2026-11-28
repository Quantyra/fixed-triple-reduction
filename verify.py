"""Run with Python 3.10+ and assertions enabled. All comparisons are exact."""
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd, isqrt

from compiler import (
    INVERSE, cnot, compile_circuit, echo_word, expand_runs, paired_h,
    positive_runs, recurrence_period, single_ccz,
)


def walsh(vector):
    values = list(vector)
    step = 1
    while step < len(values):
        for base in range(0, len(values), 2 * step):
            for i in range(base, base + step):
                left, right = values[i], values[i + step]
                values[i], values[i + step] = left + right, left - right
        step *= 2
    return values


def phase_bit(width, x, edit):
    fixed = sum((x >> first) & 7 == 7 for first in range(0, width, 3))
    masks = edit if isinstance(edit, tuple) else (edit,)
    extra = sum(mask != 0 and x & mask == mask for mask in masks)
    return (fixed + extra) % 2


def literal_phase_bit(width, x, edit):
    """Separate Boolean-monomial evaluator for the direct path sum."""
    bits = [(x >> i) & 1 for i in range(width)]
    value = sum(bits[i] * bits[i+1] * bits[i+2] for i in range(0, width, 3))
    for mask in (edit if isinstance(edit, tuple) else (edit,)):
        if not mask:
            continue
        term = 1
        for i in range(width):
            if (mask >> i) & 1:
                term *= bits[i]
        value += term
    return value % 2


def check_phase_evaluators():
    count = 0
    edits = [0] + [1 << i for i in range(6)]
    edits += [(1 << i) | (1 << j) for i in range(6) for j in range(i+1, 6)]
    for edit in edits:
        for x in range(64):
            assert phase_bit(6, x, edit) == literal_phase_bit(6, x, edit)
            count += 1
    print(f"{count} diagonal phase values agree with independent Boolean monomials")


def apply_word(word, numerators, divisor=1):
    """Exact six-wire column action, canceling a common integer at each step."""
    width = len(numerators).bit_length() - 1
    scale = isqrt(1 << width)
    assert scale * scale == len(numerators) == 1 << width
    vector = list(numerators)
    phases = {}
    for row in word:
        edit = 0 if row == INVERSE else row
        if edit not in phases:
            phases[edit] = [(-1)**phase_bit(width, x, edit) for x in range(len(vector))]
        signs = phases[edit]
        if row == INVERSE:
            vector = [sign * v for sign, v in zip(signs, walsh(vector))]
        else:
            vector = walsh([sign * v for sign, v in zip(signs, vector)])
        divisor *= scale
        common = reduce(gcd, vector, divisor)
        vector = [v // common for v in vector]
        divisor //= common
    return vector, divisor


def check_gate_columns():
    dim = 64
    sites = (5, 0, 3)
    logical_mask = sum(1 << site for site in sites)
    words = (cnot(6, 4, 1), paired_h(6, 1, 4), single_ccz(6, sites))
    for x in range(dim):
        basis = [int(y == x) for y in range(dim)]
        values, divisor = apply_word(words[0], basis)
        target = x ^ (((x >> 4) & 1) << 1)
        assert values == [divisor * int(y == target) for y in range(dim)]
        values, divisor = apply_word(words[1], basis)
        pair = (1 << 1) | (1 << 4)
        expected_twice = [
            (-1)**((x & y & pair).bit_count()) if x & ~pair == y & ~pair else 0
            for y in range(dim)
        ]
        assert [2 * v for v in values] == [divisor * v for v in expected_twice]
        values, divisor = apply_word(words[2], basis)
        sign = -1 if x & logical_mask == logical_mask else 1
        assert values == [divisor * sign * entry for entry in basis]
    print("192 exact six-wire operator columns agree, including global signs")


def literal_path_sum(layers):
    dim = 64
    signs = [[(-1)**literal_phase_bit(6, x, row) for x in range(dim)] for row in layers]
    total = 0
    for history in product(range(dim), repeat=len(layers)):
        sign = 1
        for row, x in enumerate(history):
            sign *= signs[row][x]
            if row:
                sign *= (-1)**((x & history[row - 1]).bit_count())
        total += sign
    return Fraction(total, 8**(len(layers) + 1))


def check_paths():
    fixtures = ((0,), (1,), (3,), (0, 0), (3, 9), (8, 18), (3, 9, 32))
    for rows in fixtures:
        values, divisor = apply_word(rows, [1] * 64, 8)
        assert literal_path_sum(rows) == Fraction(values[0], divisor)
    print("7 explicit cubic path sums agree with independent Walsh evolution")


def multiply(matrix, other):
    columns = list(zip(*other))
    return [[sum(a*b for a, b in zip(row, col)) for col in columns] for row in matrix]


def power(matrix, exponent):
    result = [[int(i == j) for j in range(len(matrix))] for i in range(len(matrix))]
    while exponent:
        if exponent & 1:
            result = multiply(result, matrix)
        exponent //= 2
        if exponent:
            matrix = multiply(matrix, matrix)
    return result


def check_recurrence():
    signed_walsh = [
        [(-1)**((x & y).bit_count() + int(y == 7)) for y in range(8)]
        for x in range(8)
    ]
    square = multiply(signed_walsh, signed_walsh)
    for error_denominator in (1, 2, 3, 7, 16, 31, 64, 127):
        period = recurrence_period(error_denominator)
        assert period % 2 == 0 and 1 <= period // 2 <= 7 * error_denominator
        k = period // 2
        integer_power = power(square, k)
        scale = 8**k
        error = [
            [integer_power[i][j] - int(i == j)*scale for j in range(8)]
            for i in range(8)
        ]
        gram = multiply(list(zip(*error)), error)
        # The integer identity 2 G^2 = trace(G) G certifies that the only
        # possible nonzero eigenvalue of the Gram matrix is trace(G)/2.
        trace = sum(gram[i][i] for i in range(8))
        assert [[2 * v for v in row] for row in multiply(gram, gram)] == [
            [trace * v for v in row] for row in gram
        ]
        assert trace * error_denominator**2 <= 2 * scale**2
    print("8 integer return-time bounds agree with direct 8 by 8 matrix powers")


def check_echo():
    interference = [("H", (i,)) for i in range(3)] + [("CCZ", (0, 1, 2)), ("H", (0,))]
    fixtures = (([], 1), ([("X", (0,))], -1), (interference, Fraction(1, 2)),
                (interference + [("X", (0,))], Fraction(-1, 2)))
    for gates, target in fixtures:
        width, ideal = echo_word(3, gates, 0)
        assert width == 6
        v, d = apply_word(ideal, [1] * 64, 8)
        assert Fraction(v[0], d) == target
        width, runs = compile_circuit(3, gates, 0)
        assert runs == list(positive_runs(width, ideal, 16))
        assert all(isinstance(mask, int) and mask >= 0 and mask.bit_count() <= 2
                   and reps >= 1 for mask, reps in runs)
    tof = [("TOFFOLI", (0, 1, 2))]
    width, actual_runs = compile_circuit(3, tof, 2, input_bits=3)
    _, ideal = echo_word(3, [("X", (0,)), ("X", (1,)), ("H", (2,)),
                             ("CCZ", (0, 1, 2)), ("H", (2,))], 2)
    v, d = apply_word(ideal, [1] * 64, 8)
    assert v[0] == -d and actual_runs == list(positive_runs(width, ideal, 16))
    # Expand a genuine short run and propagate the entire forward word.
    ideal = [INVERSE, 6, INVERSE]
    rows = list(expand_runs(positive_runs(6, ideal, 2)))
    v, d = apply_word(ideal, [1]*64, 8)
    w, e = apply_word(rows, [1]*64, 8)
    squared_distance = sum((Fraction(a, d) - Fraction(b, e))**2 for a, b in zip(v, w))
    assert squared_distance <= Fraction(1, 4)
    print("5 signed source fixtures and one fully expanded inverse-replacement word agree")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all assertions execute.")
    check_phase_evaluators()
    check_gate_columns()
    check_paths()
    check_recurrence()
    check_echo()
