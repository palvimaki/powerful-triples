Powerful triples and the fifth root
Research draft of 16 December 2026, revised 18 December 2026

Open Powerful-Triples.pdf for the proof, sources and examples.
The key claim about all integers assumes inequality (2).
No human referee or proof checker has verified this whole argument.
The finite search has no bearing on the validity of that assumption.

Reproduce the search

Use a 64-bit machine with a C++20 compiler that supports unsigned 128-bit integers.
Use Python 3 for the independent count and the examples.
Only verify.py needs SymPy. I used SymPy 1.14.0.

  clang++ -O3 -std=c++20 checked.cpp -o checked
  python3 smalltest.py
  ./checked
  python3 doublecheck.py
  python3 formula.py
  python3 verify.py

The full run uses one processor and several hundred megabytes of memory.
Do not supply an input to ./checked for the full range.
Use ./checked 500000 for a short test.
The program prints elapsed seconds. Expect different times on other machines.

Check the results

The final line must say PASS.
The last count must equal 9330124695.
The search must report zero hits.
The record has width 242 and starts at 105879134691.
The program compares exact fractions. It rounds ratios only for display.
Each output .txt file has the output of the program with the same base name.
The first number in doublecheck.txt gives the largest possible squarefree parameter before sieving.
The second gives the independent count. The last line gives 242 raised to the fifth power.

The small test checks prime exponents directly through 500000.
It compares the count, the hit count and the record sequence.
It also verifies the three factorizations in section 5.
The file formula.py implements section 6 with integer arithmetic.
The file verify.py checks algebraic identities and sample orders of vanishing.

Optional document rebuild

In a working copy, install ReportLab and pypdf for Python 3 and put
tectonic on the command path. Run python3 render.py to typeset paper.md.
This creates body.tex and body.pdf and replaces Powerful-Triples.pdf.

Scope of checks

The full search was repeated. All counts and records agreed.
An automated mathematical review considered the full original draft.
The revision clarifies the polynomial hypotheses and the final argument
for every fixed multiplier. See the repository overview for the limits
of these checks.
The paper has had no human peer review or formal proof verification.
