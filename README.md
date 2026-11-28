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

Montanaro gives the general circuit--cubic correspondence, bounded-occurrence exact counting and hardness of additive approximation. Aaronson and Ambainis give explicit polynomial-fold Forrelation hardness using a programmable monomial per layer. The comparison with the fixed, fully occupied partition appears in the manuscript. [Montanaro](https://arxiv.org/abs/1607.08473) · [Aaronson and Ambainis](https://arxiv.org/abs/1411.5729)

The manuscript and supporting files are available under [CC BY 4.0](LICENSE).
