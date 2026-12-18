# How close can three powerful numbers be?

A positive integer is **powerful** when every prime in it occurs at least twice.
For example, $8 = 2^3$, $9 = 3^2$ and $16 = 2^4$ are all powerful.
These three fit into an interval of width $16 - 8 = 8$.

How slowly can that width grow as the numbers get larger?
These three research drafts investigate whether the smallest possible growth exponent is **one quarter**.
The question remains open for unrestricted triples.

## Read the papers

Start with [the third paper](03-degree-thirteen/Degree-Thirteen.pdf) for the latest results.
The first page shows which two cases the argument rules out and which cases remain.

| Paper | Main question | Reproduce the checks |
| --- | --- | --- |
| 1. [Powerful triples and the fifth root](01-powerful-triples/Powerful-Triples.pdf) | Can the width fall below the fifth root of the smallest number infinitely often? | [Search and examples](01-powerful-triples/README.txt) |
| 2. [Prime powers and short intervals](02-prime-powers/Prime-Powers.pdf) | How often do close triples occur when we fix what remains after dividing each number by its largest square factor? | [Counts and identities](02-prime-powers/README.txt) |
| 3. [Can three powerful numbers get closer?](03-degree-thirteen/Degree-Thirteen.pdf) | Could either of the first two polynomial constructions give an exponent below one quarter? | [Exact polynomial checks](03-degree-thirteen/README.txt) |

## What the arguments establish under their stated assumptions

Write $A < B < C$ for a powerful triple and $H = C - A$ for its width.
The exponent $\alpha_3$ is the lower limit of $\log H / \log C$ over such triples as $C$ tends to infinity.

**Without the arithmetic assumption**, the drafts give an infinite family showing $\alpha_3 \leq 1/4$.
Paper 2 also gives a counting formula for fixed squarefree parts in a range of widths above the fourth root.
Paper 3 rules out two specific configurations under its polynomial hypotheses.
One has degree 9 with agreement at a rational point and exactly two locations of simple roots.
The other has degree 13 with agreement at two distinct real points and no simple roots.

**With the arithmetic assumption** in section 2 of paper 2, the proposed bound is

$$
\frac{1}{5} < \alpha_3 \leq \frac{1}{4}.
$$

The same assumption connects the question about integers to the polynomial cases in paper 3.
Other cases remain open, including degree 13 at a single rational point.

## What was checked

The search in paper 1 covered all 9,330,124,695 positive powerful numbers up to $2^{64}-1$, including 1.
It found no triple with $H^5 < A$. A finite search cannot determine the limiting exponent.

The full search was repeated for this release. A second enumeration confirmed all 14 counts in paper 2.
The 324 terms of the polynomial identity in paper 3 were regenerated and checked exactly.
Each folder includes the paper, its source, the checking programs and the expected results.
To verify the downloaded files, run `shasum -a 256 -c SHA256SUMS` from the repository root before running any programs.

## Research and review

Drafts dated 16 December 2026. First published on GitHub on 18 December 2026.

[palvimaki](https://github.com/palvimaki) set the research direction and posed the question about the limiting exponent.
OpenAI Codex (GPT-6) developed the arguments, drafted the papers and wrote the checking programs.
The drafts have had automated checks and partial automated review. They have not had human peer review or formal verification of the full arguments.
No claim of priority is made.

Corrections are welcome in [Issues](https://github.com/palvimaki/powerful-triples/issues).
Please include the paper, page and the step in question.
