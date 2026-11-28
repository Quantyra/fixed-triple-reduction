"""Compiler for the fixed-triple reduction, with layers in execution order.

The return of echo_word permits the formal symbol INVERSE. positive_runs
replaces every such symbol by a run of forward layers at the requested
inverse-integer error. expand_runs emits the explicit chronological word.
An integer edit is a wire bitmask of weight one (Z) or two (CZ), or zero.
The implementation also accepts disjoint intra-triple edits as used in
the companion construction. Theorem 1 needs only one edit per layer.
"""
from itertools import repeat


INVERSE = -1


def wire_mask(*sites):
    return sum(1 << site for site in sites)


def edit_masks(width, edit):
    masks = edit
    if isinstance(edit, int):
        masks = (edit,) if edit else ()
    occupied = set()
    for mask in masks:
        if mask <= 0 or mask.bit_length() > width or mask.bit_count() > 2:
            raise ValueError("invalid Z or CZ edit")
        if len(masks) > 1:
            first = ((mask & -mask).bit_length() - 1) // 3
            last = (mask.bit_length() - 1) // 3
            if first != last or first in occupied:
                raise ValueError("parallel edits must occupy distinct triples")
            occupied.add(first)
    return masks


def diagonal(mask):
    """Q = B^-1 (B Q)."""
    return [mask, INVERSE]


def x_diagonal(mask):
    """H_all Q H_all = (B Q) B^-1 since D commutes with Q."""
    return [INVERSE, mask]


def cnot(width, control, target):
    middle = next(i for i in range(width) if i not in (control, target))
    z_control = diagonal(wire_mask(control, middle))
    x_control = x_diagonal(wire_mask(middle, target))
    return (z_control + x_control) * 2


def swap(width, first, second):
    forward = cnot(width, first, second)
    return forward + cnot(width, second, first) + forward


def paired_h(width, first, second):
    mask = wire_mask(first, second)
    return diagonal(mask) + x_diagonal(mask) + diagonal(mask) + swap(width, first, second)


def full_h(width):
    return [step for first in range(0, width, 2) for step in paired_h(width, first, first + 1)]


def single_ccz(width, sites):
    """Extract CCZ on (3,1,2), then relabel with explicit SWAPs."""
    fixed_diagonal = [0] + full_h(width)
    shear = cnot(width, 3, 0)
    isolated = (fixed_diagonal + shear) * 2
    labels = list(range(width))
    exchanges = []
    for destination, source in zip((3, 1, 2), sites):
        current = labels.index(source)
        if current != destination:
            exchanges.append(swap(width, current, destination))
            labels[current], labels[destination] = labels[destination], labels[current]
    before = [step for gate in exchanges for step in gate]
    after = [step for gate in reversed(exchanges) for step in gate]
    return before + isolated + after


def echo_word(data_wires, gates, output):
    """Ideal word with <0|word|+> = 1-2p; the spare wire absorbs unmatched Hs."""
    if data_wires < 1 or not 0 <= output < data_wires:
        raise ValueError("invalid source width or output wire")
    width = 6 * ((data_wires + 6) // 6)
    schedule = []
    for name, sites in gates:
        if len(set(sites)) != len(sites) or any(not 0 <= i < data_wires for i in sites):
            raise ValueError("invalid source gate wires")
        if name == "H" and len(sites) == 1:
            step = paired_h(width, sites[0], data_wires)
        elif name == "X" and len(sites) == 1:
            step = x_diagonal(wire_mask(*sites))
        elif name in ("Z", "CZ") and len(sites) == (1 if name == "Z" else 2):
            step = diagonal(wire_mask(*sites))
        elif name == "CCZ" and len(sites) == 3:
            step = single_ccz(width, sites)
        else:
            raise ValueError("unsupported source gate")
        schedule.append(step)
    # Every compiled logical operation is an involution as a whole.
    echo = schedule + [diagonal(1 << output)] + list(reversed(schedule))
    return width, full_h(width) + [step for gate in echo for step in gate]


def recurrence_period(denominator):
    """Find even t with ||(H^3 CCZ)^t-I|| <= 1/denominator by exact arithmetic."""
    if not isinstance(denominator, int) or denominator < 1:
        raise ValueError("positive integer precision denominator required")
    previous, current = 2, -3
    scale = 2
    for k in range(1, 7 * denominator + 1):
        # current / 2^k = 2 cos(2k theta), where 2 cos(2 theta) = -3/2.
        if (2 * scale - current) * denominator**2 <= scale:
            return 2 * k
        previous, current = current, -3 * current - 4 * previous
        scale <<= 1
    raise ArithmeticError("Dirichlet recurrence bound failed")


def positive_runs(width, word, error_denominator):
    """Yield (phase mask, repetitions). Total error is <= 1/error_denominator."""
    if width < 6 or width % 6 or not isinstance(error_denominator, int) or error_denominator < 1:
        raise ValueError("require width divisible by six and a positive precision denominator")
    inverses = word.count(INVERSE)
    period = recurrence_period(error_denominator * (width // 3) * inverses) if inverses else 0
    for step in word:
        if step == INVERSE:
            yield 0, period - 1
        else:
            edit_masks(width, step)
            yield step, 1


def expand_runs(runs):
    for mask, count in runs:
        yield from repeat(mask, count)


def compile_circuit(data_wires, gates, output, input_bits=0, error_denominator=16):
    """Compile an explicit classical input and chronological real circuit.

    A gate is (name, sites). For TOFFOLI, sites lists the two controls
    followed by the target. The low bit of input_bits is wire zero.
    Returns (physical_width, [(edit, repetitions), ...]).
    """
    if data_wires < 1 or not isinstance(input_bits, int) or not 0 <= input_bits < (1 << data_wires):
        raise ValueError("input_bits must fit the positive source width")
    logical = [("X", (wire,)) for wire in range(data_wires) if (input_bits >> wire) & 1]
    for name, sites in gates:
        if name == "TOFFOLI":
            if len(sites) != 3:
                raise ValueError("TOFFOLI requires two controls and one target")
            target_gate = ("H", (sites[2],))
            logical.extend((target_gate, ("CCZ", sites), target_gate))
        else:
            logical.append((name, sites))
    width, word = echo_word(data_wires, logical, output)
    return width, list(positive_runs(width, word, error_denominator))
