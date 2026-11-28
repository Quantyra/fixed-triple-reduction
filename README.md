# A fixed disjoint cover by cubic terms for bounded-error quantum circuit decisions

Daniel Fredriksen, Quantyra Inc. · [Manuscript](manuscript.pdf) · [LaTeX source](manuscript.tex)

Every layer in the constructed circuit uses the same partition into triples. Each triple supplies a cubic term, and the layer permits one optional sign edit on one or two wires. The signed amplitude differs from the original decision bias by at most 1/16. Every variable in the Boolean path expansion belongs to exactly one cubic, including each boundary variable. The manuscript proves a restricted completeness result for a promise problem. Ordinary BPP versus BQP remains open.

## Reproduce the calculation

Run the following command with Python 3.10 or later from this directory.

~~~sh
python -B verify.py
~~~

The checker compares 192 six-wire operator columns, seven small direct path sums, eight return-time bounds, five signed source examples and one fully expanded inverse-replacement word. It uses integer and rational arithmetic throughout. The mathematical proof supplies the uniform bounds for larger inputs.

The reference compiler accepts chronological gates, the designated output wire and an optional binary input. For example, these three logical bits start at 011 with the low bit numbered zero. Toffoli sets logical bit two.

~~~python
from compiler import compile_circuit, expand_runs

width, runs = compile_circuit(3, [("TOFFOLI", (0, 1, 2))], output=2, input_bits=3)
number_of_layers = sum(repetitions for edit, repetitions in runs)
layers = expand_runs(runs)
~~~

The iterator emits all physical layers in order. A nonzero integer edit selects the wires of a Z or CZ by bitmask. Large explicit words can be consumed incrementally. The run-length list stores consecutive repetitions of the fixed zero-edit layer.

To rebuild the PDF use Tectonic 0.17.0, set the environment variable SOURCE_DATE_EPOCH to 1795737600, and run the command below from this directory.

~~~sh
tectonic manuscript.tex
~~~

Montanaro gives the general circuit-to-cubic correspondence, bounded-occurrence exact counting and hardness of additive approximation. Aaronson and Ambainis give explicit polynomial-fold Forrelation hardness using a programmable monomial per layer. The comparison with the fixed, fully occupied partition appears in the manuscript. [Montanaro](https://arxiv.org/abs/1607.08473) · [Aaronson and Ambainis](https://arxiv.org/abs/1411.5729)

The manuscript and supporting files are available under [CC BY 4.0](LICENSE).

The exact diagnostics test five ideal signed source words and their run counts, plus one fully expanded toy inverse replacement at precision denominator 2. They do not propagate all forward layers of the precision-16 source fixtures: even the single-Toffoli example above emits 7,152,220 layers. The direct path sum now uses a separate literal Boolean-monomial evaluator, while operator propagation uses the bit-mask evaluator. An additional 1,408 exact phase checks cover identity, every single-wire edit and every two-wire edit at width six. Generic identities and the global approximation bound have the written proofs in the manuscript. The explicit output bound is O(N^3(s+1)^2). If the optional error_denominator parameter is increased, the bound is polynomial in that denominator's value, not its binary length.

## Scope and review

Ordinary BPP versus BQP remains open. This is an informal preprint with executable finite checks, not Lean certification or human peer review. See [review evidence and dispositions](review.md) and the prospective [full-manuscript Lean assurance plan](lean-certification-plan.md).

Version DOI: https://doi.org/10.5281/zenodo.24623150. Companion: https://doi.org/10.5281/zenodo.24623152.
