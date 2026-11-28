> Actual provider-native AI review. Only operator workspace paths are redacted. Full original report and runtime hashes are retained. The verdict covers the stated lens and source, not missing reviewers or formal certification.

I'll review the frozen fixed-triple manuscript on its own, then check the cited primary statements against the public papers. The verdict will come from that reading, not from any earlier report.**GO.** No unresolved actionable finding remains inside the declared informal-preprint contract. Theorem 1, the gate and inverse lemmas, the path-sum normal form, and the prior-work comparison all hold on the supplied v1.0.1 text. Ordinary BPP versus BQP stays open. This is not Lean certification, human peer review, or a novelty certificate.

## What was reviewed

The review is of the fixed-triple compiler preprint only: the manuscript text supplied with this request, checked against the frozen tree `[private review workspace]\go-candidate\fixed-triple-reduction`. That tree contains `manuscript.tex`, `compiler.py`, `verify.py`, `README.md`, citation and Zenodo metadata, `evidence/primary-source-checks.json`, and `evidence/reproduction-v1.0.1.json`. `gauss.py`, `padding.py`, and `verify_padding.py` are not in this tree. Historical files under `reviews/` were not used. The original repository was not opened and nothing was written.

SHA-256 values were not recomputed. `verify.py` was not executed. The author reproduction receipt is author-side evidence, not this run.

## Mathematical verification done here

The ideal word is exact, and the forward approximation meets the stated bound.

The layer is \(BE=H_ND E\), with \(D\) the product of \(\mathrm{CCZ}\) on a fixed partition into triples. \(E\) diagonal commutes with \(D\), so \(B^{-1}(BE)=E\) and \((BE)B^{-1}=H_NEH_N\). On a hybrid basis, computational \(\mathrm{CZ}_{ij}\) and the global-Hadamard conjugate of \(\mathrm{CZ}_{jk}\) act on the ancilla as \(Z^u\) and \(X^v\). The chronological word \(CTCT\) is exactly \(\mathrm{CNOT}_{i\to k}\) with global phase \(+1\), and three such gates are a swap. The paired-Hadamard calculation \((CTC)_{x,y}=\frac12(-1)^{x_1y_2+x_2y_1}\) is \((H\otimes H)\mathrm{SWAP}\); the explicit extra swap restores \(H\otimes H\). The shear \(x_0\leftarrow x_0+x_3\) changes the cubic by exactly \(x_3x_1x_2\). Conjugation by at most three swaps moves that \(\mathrm{CCZ}\) onto any ordered triple. Each of these nets is an involution, so the echo \(U^\dagger Z_o U\), after \(H_N\ket{+^N}=\ket{0^N}\), has all-zero amplitude \(1-2p\).

A logical Hadamard is realized as \(H_iH_n\) on the reserved wire \(n\). The echo contains twice as many of those factors as \(U\). They commute with the data gates and cancel. The opening \(H_N\) is the preparation change of basis, not an extra unpaired \(H_n\). Width \(6\lceil(n+1)/6\rceil\) matches the theorem’s smallest multiple of six at least \(n+1\), and it always leaves a third wire for the CNOT ancilla.

On one triple, \(J=H^{\otimes3}\mathrm{CCZ}\) is the involution \(H^{\otimes3}\) off \(\mathrm{span}\{\ket{111},H^{\otimes3}\ket{111}\}\). On that plane the determinant is \(1\), the trace is \(1/\sqrt2\), and the eigenvalues are \(e^{\pm i\theta}\) with \(\cos(2\theta)=-3/4\). The recurrence \(a_0=2\), \(a_1=-3\), \(a_{j+1}=-3a_j-4a_{j-1}\) is the integer form of \(a_j/2^j=2\cos(2j\theta)\). The test \((2\cdot 2^j-a_j)K^2\le 2^j\) is exactly the squared chord. Dirichlet’s box argument supplies a \(j\le 7K\). The code searches that same range and replaces each formal inverse by \(2j-1\) copies of \(B\).

For \(K=16bM\), tensor telescoping gives \(\lVert B^{2j}-I\rVert\le b/K\), and unitary telescoping gives total error at most \(Mb/K=1/16\), including the sign of the amplitude. The expanded length is at most \(S_0+2jM\le S_0+224bM^2\). With \(M\le S_0=O(N(s+1))\) and \(b=N/3\), that is \(O(N^3(s+1)^2)\). The bit cost of the recurrence and of writing the word is polynomial. For a source already amplified to \(p\le 1/6\) or \(p\ge 5/6\), \(|1-2p|\ge 2/3\), so the image satisfies \(|A|\ge 2/3-1/16=29/48\). The margin to the promise boundary \(\pm 1/2\) is \(5/48\), so the closed error \(1/16\) stays inside the promise. Negative \(A\) is acceptance, which matches high output probability.

The path sum has prefactor \(2^{-N(L+1)/2}\): one preparation Hadamard and \(L\) layer Hadamards. Both boundary rows carry the fixed cubic. Each variable sits in one cubic monomial; its other appearances are at most two neighboring dots and one degree-at-most-two edit. `compiler.py` emits a single integer edit per layer on the Theorem 1 path. Tuple edits exist only as an extra API.

Membership is consistent. \(A(V)=\bra{0}VH_N\ket{0}\) is real. The Hadamard test that accepts ancilla outcome one has probabilities at least \(3/4\) and at most \(1/4\) on the two promise sides. Total operator-norm synthesis error \(1/32\) moves those probabilities to at least \(47/64\) and at most \(17/64\). A constant number of repetitions then puts the problem in \(\mathrm{PromiseBQP}\). The hardness direction is one deterministic polynomial-time many-one reduction: real-gate translation, source amplification, then this compiler. Total languages are the special case in which the source promise is trivial. The target promise problem is not claimed to be total.

The checker matches those claims on the instances it names: two phase evaluators, 22 edits times 64 strings (1,408), three width-6 operator families (192 columns), seven path sums, eight return times, and five ideal echoes plus one fully expanded inverse word at denominator 2. Those are finite correspondences. The uniform bound is the written proof.

## Prior work, and the challenges that do not break the claims

Primary pages actually opened:

- Montanaro, arXiv:1607.08473 HTML. Proposition 1 is the \(H,Z,\mathrm{CZ},\mathrm{CCZ}\) amplitude-to-gap correspondence, normalization \(\mathrm{gap}(f)/2^{h/2+\ell}\), for circuits that start and end with Hadamard columns. Proposition 7 is \(\#\mathrm{P}\)-hardness of exact gap when each variable occurs in at most three terms. Proposition 8 is \(\mathrm{BQP}\)-hardness of additive approximation to absolute error \(\frac13\cdot 2^{(n+w(f))/2}\). None of these requires the same occupied triple partition in every row.
- Aaronson–Ambainis, arXiv:1411.5729 HTML. Theorem 25 is \(\mathrm{PromiseBQP}\)-hardness of explicit polynomial-fold Forrelation with one monomial of at most three bits per function. The two-qubit gadget satisfies \(H^{\otimes2}CH^{\otimes2}CH^{\otimes2}CH^{\otimes2}=S H^{\otimes2}\), and the paper tracks \(S\) by swapping labels. Theorem 26 reduces depth-\(d\) \(\{H,\mathrm{CCSIGN}\}\) simulation to \((2d+1)\)-fold Forrelation whose phases are arbitrary degree-3 polynomials. The manuscript’s sentence that the swap is restored explicitly, rather than tracked by relabeling, matches that text.
- Vasconcelos, arXiv:2609.34659 HTML, Section 9, including §9.2 and Lemma 19. The structured Fourier form uses circuit-dependent, pairwise disjoint nonlinear blocks (bounded AND, unbounded AND, threshold, or controlled parity). Those blocks are not a fixed triple partition repeated in every row. Partial Hadamards are filled in by the Aaronson–Ambainis gadget.
- Aharonov, quant-ph/0301040 HTML. Definition 3 is computational universality with polylogarithmic overhead in \((n,t,1/\varepsilon)\). Theorem 2 shows \(\{\mathrm{Toffoli},H\}\) meets it; the explicit step replaces each \(\Lambda(P(i))\) by four real gates and one shared qubit. “Polynomial overhead” in the manuscript is the weaker true statement.
- Dawson–Nielsen, quant-ph/0505030. Solovay–Kitaev approximates any target in \(\mathrm{SU}(d)\) to operator-norm error \(\varepsilon\) by a word of length \(O(\log^c(1/\varepsilon))\), on that same space. Later commentary on this algorithm records it as ancilla-free. The controlled gates in the membership argument have constant arity and determinants in the determinant group of a standard universal set, so the same operator-norm reading applies on their own supports. The \(1/32\) budget is then a valid constant-gap argument.
- Dawson et al., quant-ph/0408129. Hadamard–Toffoli amplitudes are exponential sums of \(\mathbb F_2\) polynomials. The manuscript’s “earlier path-sum” citation is fair.
- Pashayan–Wallman–Bartlett, arXiv:1503.07525 and Phys. Rev. Lett. 115, 070501 (2015). The Monte Carlo rate is set by the 1-norm of the quasiprobability.

Further searches for a fixed, mandatory, every-layer cubic cover as a \(\mathrm{PromiseBQP}\)-complete circuit form also hit Mazumder, arXiv:2610.01024 (T-count of one disjoint \(\mathrm{CCZ}\) layer); transversal logical-\(\mathrm{CCZ}\) code constructions; Bremner–Jozsa–Shepherd IQP; Shepherd’s global-Hadamard model; Mantri, arXiv:2609.11830 (oracle separations in Shi’s Fourier hierarchy); and Vasconcelos, arXiv:2609.07060 (2-fold Forrelation in \(\mathrm{QAC}^0\)). Those are different theorems. A missed paper would not prove novelty; among the papers retrieved, none already states this occupied-cover promise problem.

The restricted form is a real strengthening. Montanaro and Aaronson–Ambainis prove hardness for broader phase polynomials. Hardness of a larger set does not put this subset in \(\mathrm{PromiseBQP}\). Forcing every cubic of one fixed partition, including both boundary rows, changes the unitary. Cancelling that fixed \(D\) is the inverse-recurrence argument, not a relabeling of Theorem 25.

Concrete attempts that fail against this paper:

- Odd logical-Hadamard count, cross-triple \(\mathrm{CZ}\), and \(p=1/6\) all stay inside the proof. The signed image on the amplified promise is the interval of radius \(1/16\) about \(\pm 2/3\), which lies entirely on the correct side of \(\pm 1/2\).
- Errors add at most by the unitary triangle inequality. Coherent accumulation cannot exceed \(1/16\).
- \(J^{2j}\) is exactly the identity off the one plane, so the chord is the operator norm.
- The compiler reads the whole source circuit and writes one nonadaptive word. It does not claim history-adaptive compilation.
- Grouped, coherent, or algebraically simplified estimators are not claimed to be hard. The promise problem is in \(\mathrm{PromiseBQP}\) by the Hadamard test.

## Sampling boundary

The companion’s second-moment theorem is not a theorem of this paper, and this GO does not certify it. Pashayan, Wallman, and Bartlett bound the samples used by one quasiprobability Monte Carlo method. A lower bound on \(\mathbb E_q|c_h/q(h)|^2\), even for the best \(q\propto|c_h|\) and even when \(q\) may depend on the whole circuit, limits that single-history estimator. It does not limit every sign algorithm. Coherent sums of several histories, a different grouping, or an algebraic deletion of a recognizable padding prefix are different procedures. The eight-layer prefix is a fixed word with an efficient formal inverse, so an algorithm that strips it never enters the padded estimator. Chebyshev converts a large second moment into a sample lower bound only for averages of that same estimator. The companion text already says this. A defect in the compiler would affect only the companion corollary that imports the compiler. It would not move the standalone estimator bound, and the estimator bound does not move Theorem 1.

## Findings

No actionable finding.

Closed checks, not open notes: proposition and theorem numbers on the arXiv HTML copies; the paired-Hadamard attribution; the \(29/48\) gap; the length constant \(224\); one cubic occurrence per variable, including both boundary rows; ancilla-free constant-support synthesis at total error \(1/32\); and the separation between the compiler promise problem and a general classical sample lower bound.

## Intrinsic scope

These limits stay in force under GO.

- The artifact is an informal mathematical preprint with finite executable checks. It does not claim Lean acceptance, human peer review, or a priority certificate.
- \(\mathrm{PromiseBQP}\)-completeness is for a gapped promise problem. The target is not asserted to be a total language. Whether every uniform quantum language has a bounded-error polynomial-time classical decider is open.
- Aharonov and Dawson–Nielsen are imported, not reproved. Aharonov’s real simulation uses one shared extra qubit. Dawson–Nielsen is stated for \(\mathrm{SU}(d)\); the membership claim uses the operator-norm consequence for these constant-arity gates.
- The Python checks are finite. They do not propagate the multi-million-layer Toffoli expansion. The README’s layer count \(7{,}152{,}220\) was not recomputed here.
- The theorem allows one \(Z\) or \(\mathrm{CZ}\) per layer. A variable precision denominator makes the length polynomial in the denominator’s value, not in its bit length. The stated theorem fixes the denominator at \(16\).
- Journal typeset PDFs of SICOMP and J. Phys. A were not opened. The numbers above were checked on the arXiv HTML that the bibliography links.
- Searches can miss a closer paper. Absence of a hit is not a novelty proof.
- This review did not run the checker, recompute file hashes, inspect the PDF pages, or examine the companion’s Gauss-sum and padding programs.

## Operations

Read the supplied manuscript, compiler, and checker, and listed the frozen directory. No shell, Git, file write, subagent, Lean, Lake, or SSH. Web searches and page fetches covered arXiv HTML or PDF text for 1607.08473, 1411.5729, 2609.34659, quant-ph/0301040, quant-ph/0505030, quant-ph/0408129, and 1503.07525, plus the neighboring searches named above. The PRL page for 10.1103/PhysRevLett.115.070501 is paywalled past the abstract; the arXiv copy of that paper supplied the abstract.