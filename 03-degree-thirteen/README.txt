Can three powerful numbers get closer?
Research draft of 16 December 2026, revised 18 December 2026

Open Degree-Thirteen.pdf first. Page 1 gives the result and scope.
Pages 2 to 9 exclude the degree thirteen case with two real contacts.
Page 10 gives a separate lemma in odd degree.
Pages 11 to 14 exclude degree nine over the rationals with two simple sites.
Pages 15 and 16 connect those results to the problem over integers.
Pages 16 and 17 explain how two possible examples would give actual integers.

The source is paper.md. See ../02-prime-powers/Prime-Powers.pdf for the
conditional reduction. Its smaller degree cases were open in that earlier draft.
The present work does not establish an exact exponent for unrestricted triples.
It makes no claim to priority.

Reproducing the exact checks

Use Python 3.11 or later with SymPy 1.14.0. Keep assertions enabled.
Run each command from this folder. The expected output is in checks.txt.

  python3 verify_seven.py
  python3 case_a.py
  python3 verify_identity.py
  python3 verify_nine.py
  python3 degree_bounds.py

The third and fifth need only the standard library.
The first constructs the two determinants on page 6.
The second constructs the two resultants on page 8.
The third uses integer polynomial multiplication to check all 324 terms of
identity.json against the five equations on page 9.
The fourth checks the algebra on pages 12 to 14, including rational roots.
The fifth enumerates the degrees on page 16 using integer arithmetic.

Optional discovery step

In a disposable copy with python-flint 0.9.0 and SymPy 1.14.0, use
  python3 certificate.py
This rebuilds identity.json and can replace the existing list.
It imports derive.py, chooses independent columns modulo 1009 and solves
a rational system exactly. It checks every row before writing.
The standard library checker does not use either discovery program.

To rebuild the paper in a copy, run render.py with Python, ReportLab,
pypdf and the tectonic executable. This recreates Degree-Thirteen.pdf.

Limits of verification

These are exact polynomial checks. They do not prove the translation of
the mathematical hypotheses into those polynomial equations.
An automated mathematical review considered the full original draft.
The revision explains a division in the first arrangement and how to
choose the common square in the degree eighteen construction.
The paper has had no human peer review or formal proof verification.
The sources linked on page 15 do not verify the results in this paper.
