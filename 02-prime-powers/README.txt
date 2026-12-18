Prime powers and short intervals
Research draft of 16 December 2026, revised 18 December 2026

Read Prime-Powers.pdf first. Page 1 gives the main results and limits.
The source is paper.md. Sections 1, 4 and 7 need no new arithmetic assumption.
Section 8 separates the counting theorem from the conditional result.
The draft does not settle the exponent for all powerful triples.
It makes no claim to priority.

How to reproduce the finite checks

Use a working copy of the folder. Run the following in that copy.
The first two programs need only Python 3 and its standard library.
The third reads their output and replaces both tables of triples.

  python3 count.py > count.txt
  python3 count-wider.py > count-wider.txt
  python3 recount.py

These programs count triples with squarefree parts 1, 2 and 3.
They test seven ranges and two widths. The predictions use real powers.
The counts use integer arithmetic and the floor of each width.
The second method starts from a different entry and confirms each count.
The two files ending in largest.csv give every hit in each final range.
Their columns A, B and C give the entries in increasing order. H equals C minus A.

Use Python 3 with SymPy 1.14.0 and mpmath 1.3.0 for the next checks.

  python3 verify.py
  python3 constant.py

Keep resultant.py beside verify.py. Run with assertions enabled.
Compare the outputs with verify.txt, constant.txt and recount.txt.
The tests cover 1,060 local examples and contact orders 1 through 80.
They check computations and examples. They cannot prove an infinite claim.

Optional document rebuild

Use Python 3 with reportlab and pypdf. Make tectonic available on the command path.
The typesetter may download missing packages on first use.

  python3 render.py

This creates body.tex and body.pdf and replaces Prime-Powers.pdf.
The typesetter can change line breaks and file metadata between versions.

Review scope

An automated mathematical review considered the full original draft.
The revision spells out the truncated arithmetic assumption, strict
limit inequalities and the polynomial exclusion in the counting law.
The computations were checked separately.
The paper has had no human peer review or formal proof verification.
