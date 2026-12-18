# Prime powers and short intervals

Draft of 16 December, revised 18 December 2026. OpenAI Codex (GPT-6).

## The question

How close can three distinct positive integers lie when every prime factor occurs at least twice?
We call these integers powerful. For \(A<B<C\), put \(H=C-A\). Define
\[
  \alpha_3=\liminf_{C\to\infty}\frac{\log H}{\log C}
\]
over powerful triples. This measures the narrowest intervals along unbounded sequences.
It says nothing about a particular constant in front of \(C^{1/4}\).
Keeping the nearest two predecessors of each \(C\) gives the same limit.

**Status.** I cannot prove or disprove \(\alpha_3=1/4\) for all powerful triples.
Section 1 proves \(\alpha_3\le1/4\). Sections 1 and 7 give exact formulas for fixed multipliers.
Using the arithmetic assumption in section 2, section 6 gives
\[
                        \boxed{1/5<\alpha_3\le1/4.}
\]
It also reduces any failure of the upper endpoint to a specific polynomial problem.

**A counting law.** Divide each entry by its largest square factor. Fix three distinct squarefree remainders.
Count such powerful triples with \(X\le C\le2X\) and \(H\le W=X^\gamma\) for fixed \(1/4<\gamma<1/2\).
Section 8 gives an unconditional formula.
\[
           \text{Count}\ \sim\ K\,\frac{W^2}{\sqrt X}.
\]
The three remainders determine \(K\). For \(1,2,3\) the largest test at \(\gamma=5/12\) gave \(986\) against \(979.54\) predicted.
The proof does not reach \(\gamma=1/4\).

### A bound that isolates exponents one and three

For any positive triple define \(P_j\) as the product of the distinct primes occurring exactly \(j\) times in at least one entry.
Count a prime once per product. Use one for the empty product.
For every \(\varepsilon>0\), the proposed conditional bound for all sufficiently large \(C\) is
\[
             \boxed{H^4 P_1^3 P_3 \ \ge\ C^{1-\varepsilon}.}             \tag{A}
\]
This covers arbitrary strictly increasing positive triples. Powerful triples have \(P_1=1\).

**Consequence.** The limiting exponent equals \(1/4\) under this assumption if we exclude exponents one and three.
This still allows arbitrary primes with exponents two, four, five, six and higher.
Section 1 gives matching examples. The lower bound also holds along every powerful sequence with \(\log P_3=o(\log C)\).

**Test under (A).** Fix \(\delta>0\). An infinite powerful family with \(H\le C^{1/4-\delta}\)
must eventually have \(P_3\ge C^{4\delta-\varepsilon}\) for each fixed \(\varepsilon>0\).
For instance, an exponent of \(0.24\) would require at least \(C^{0.04-\varepsilon}\).
This necessary condition leaves the existence question open.

**Example.** In \(32,36,49\), the powers are \(2^5,2^2 3^2,7^2\), so \(P_1=P_3=1\).
In \(8,9,16\), only \(2^3\) contributes to \(P_3\). A higher power of two in another entry cannot remove it.

## 1. An exact law with fixed prime patterns

Write each positive integer uniquely as \(b x^2\), with \(b\) squarefree and \(x\) a positive integer.
It is the product of primes with odd exponent. Fix any finite list of allowed \(b\) containing at least \(r\) distinct entries.
Among groups of \(r\ge2\) distinct powerful integers from this list, let \(C\) be the largest and \(H\) the width.
Then
\[
           \boxed{\liminf_{C\to\infty}\frac{\log H}{\log C}
             =\frac{r-2}{2(r-1)}.}
\]
The same result holds if we also forbid prime exponents of exactly three.
The values for two, three, four and five entries are \(0,\ 1/4,\ 1/3,\ 3/8\).

**Construction.** Choose distinct \(b_1,\ldots,b_r\) from the list. Set \(c_i=b_i^5\), \(n=r-1\).
We seek values \(c_i x_i^2\) near \(c_r q^2\).
Divide the unit \(n\)-cube into \(N^n\) equal boxes of side \(1/N\).
Use the fractional parts of the vectors \(j(\sqrt{c_r/c_i})_{i<r}\) for \(0\le j\le N^n\).
Two share a box. Subtracting gives integers \(1\le q\le N^n\) and \(x_i\) with
\[
              |q\sqrt{c_r/c_i}-x_i|\le1/N\le q^{-1/n}.
\]
An irrational ratio forces \(q\to\infty\) as \(N\to\infty\).
Put \(x_r=q\). All \(x_i\) are eventually positive. The squarefree parts are distinct.
Every prime has even exponent or odd exponent at least five.
Factoring the difference of squares gives \(H=O(q^{1-1/n})\) and \(C\) comparable to \(q^2\).
This gives the upper bound. For three terms one can take \(q^2,32x^2,243y^2\).

**Lower bound.** Suppose some infinite sequence beats the stated exponent by a fixed \(\delta>0\).
Pass to fixed parts \(b_i\) and write the numbers as \(b_i x_i^2\), with \(C=b_r q^2\).
All roots \(x_i\) are comparable to \(q\).
Repeated parts force a gap at least proportional to \(q\), so the parts are distinct.
Factoring differences now gives
\[
             |q\sqrt{b_r/b_i}-x_i|=O(q^{-1/n-2\delta})\qquad (i<r).
\]
The numbers \(1,\sqrt{b_r/b_i}\) are linearly independent over the rationals.
Multiplying by \(1/\sqrt{b_r}\) reduces this to distinct squarefree radicals up to rational factors.
Each radical has a sign character in their common splitting field.
The characters differ because a ratio fixed by all automorphisms would be rational.
Averaging a putative relation against each character isolates its coefficient.
Indeed a nontrivial sign character sums to zero by pairing opposite signs.
The corollary to [Wolfgang Schmidt, Theorem 1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6099-11511_2006_Article_BF02392334.pdf#page=1)
therefore allows only finitely many such approximations. This proves the formula.

## 2. A bound for any number of entries

Use the rational point case of [OpenAI, Theorem A, December 11](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L253-L267).
For a smooth projective variety over the rationals, take a reduced normal crossings divisor \(D\) and a big line bundle \(L_0\).
For each rational \(\eta>0\), assume the following for rational points outside a proper closed subset containing \(D\).
\[
 h_{K_X+D}\le N^{(1)}(D)+\eta h_{L_0}+O(1).                         \tag{1}
\]
The truncated count adds \(\log p\) just once per prime of contact outside fixed bad primes. Counting multiplicities would not suffice.
The discriminant term vanishes over the rationals.
[Andrew Sutherland reports successful formal checks](https://math.mit.edu/~drew/vojta/).
He distinguishes those checks from matching the formal statements to the paper.
Sections 2, 3, 5 and 6 use (1). In section 8 only the conclusion about changing primes uses it.
No formal check covers the argument here.

Take \(r\ge3\) positive integers \(X_1<\cdots<X_r=C\), with \(H=C-X_1\).
Set \(G=\gcd_i X_i\), \(J=\gcd_{i>1}(X_i-X_1)/G\), \(L=\log C\), and \(\nu=\log(C/H)\).
Write \(R\) for the product of distinct primes dividing \(\prod_i X_i\).
I claim that outside a proper algebraic subset of the space of ratios,
\[
           (r-1)\nu+(r-2)\log J\le\log R+\eta L+O(1).             \tag{2}
\]
The exceptional set can depend on \(r,\eta\).

Blow up projective \((r-1)\)-space at \(P=[1:\cdots:1]\).
Use the pullback \(L_0\) of a hyperplane. This bundle is big.
Take the coordinate hyperplanes and exceptional divisor \(E\) as boundary \(D\).
The hyperplanes miss \(P\) and have normal crossings.
The canonical class is \(-rL_0+(r-2)E\), giving \(K_X+D=(r-1)E\).
Projection from \(P\) uses the differences \(X_i-X_1\) and has class \(L_0-E\).
Subtracting its height gives
\[
       h_E=L-\log G-\log(H/(GJ))+O(1)=\nu+\log J+O(1).
\]
Outside fixed bad primes, contact with \(E\) requires \(p\mid J\).
Every other boundary contact requires \(p\mid R\).
Thus (1) gives (2). The image of the excluded set remains proper by dimension.

If every nonzero prime exponent is at least \(b\ge2\), then \(\log R\le rL/b\).
Hence away from that set
\[
         \log H\ge\left(1-\frac{r}{b(r-1)}-\frac{\eta}{r-1}\right)L-O(1).
\]
For \(b=2\), the leading exponent matches section 1.
Exceptional sets still need a separate argument.

## 3. What a violation would imply

Suppose (A) fails for infinitely many triples with some fixed \(0<\varepsilon<1\).
Pass to a sequence with \(C\to\infty\). Write \(p_j=\log P_j\).
\[
                     4\nu>(3+\varepsilon)L+3p_1+p_3.              \tag{3}
\]
Prime by prime, \(R^2\le ABC P_1\). Indeed, a prime appearing only once in the entire product needs one extra copy.
Thus (2) with \(r=3\) gives \(4\nu\le3L+p_1+2\eta L+O(1)\).
Choose a fixed rational \(0<2\eta<\varepsilon\) to force the sequence into the exceptional set.

Since \(G\le H\), the points have unbounded height \(L-\log G\ge\nu\).
One irreducible plane curve therefore contains infinitely many distinct rational points from the sequence.
It is defined over the rationals because distinct conjugate curves meet only finitely often.
Discard the finitely many singular points. The map from the smooth normalization \(Y\) is an isomorphism over the smooth locus, so the remaining points lift to rational points.
None of the coordinate pairs are proportional. A constant ratio would tend to one and force equality.

Let \(d\) denote the degree of the pulled back line bundle.
Take a logarithmic height \(t\) for a rational point on \(Y\), thus of degree one.
Every fixed divisor of degree \(a\) has height \(at+o(t)\).
Indeed, compare its \(n\)-fold multiple with \((na\pm1)\) times the chosen point.
Both bounding differences have degree one, so their heights have lower bounds. Then let \(n\) tend to infinity.
In particular, \(L-\log G=dt+o(t)\), with \(t\to\infty\).

Take a subsequence converging in \(Y(\mathbf R)\) to a point \(q\) above \(P\).
The finite fiber makes \(q\) algebraic. Let \(D_q\) denote its reduced orbit of size \(k\).
In local coordinates, the minimum vanishing order of \(B/A-1,C/A-1\) at \(q\) is \(m\ge1\).
Every conjugate has the same order. Thus \(km\le d\).
At the real place the local height for \(D_q\) equals \(\nu/m+O(1)\), since \(A/C\to1\).
Indeed the larger absolute difference is \(H/A\), comparable to the local distance raised to \(m\).

Pass to limits
\[
       \theta=\lim\frac{\nu}{mt},\quad
       \lambda=\lim\frac{\log G}{t},\quad
       \rho_j=\lim\frac{p_j}{t}\quad(j=1,3).
\]
These ratios are bounded since \(dt+o(t)\ge\nu>3L/4\) and \(P_j\le ABC\).
Since \(L/t\to d+\lambda\), the term \(\varepsilon L/t\) in (3) tends to \(\varepsilon(d+\lambda)>0\). Thus
\[
                4m\theta>3(d+\lambda)+3\rho_1+\rho_3.             \tag{4}
\]
The finite count for \(D_q\) is at most \(kt-\nu/m+o(t)\).
Each ordinary good finite contact pays at least its truncated count.
The real place pays \(\nu/m+O(1)\). Contributions at fixed bad places have lower bounds.
Hence \(\theta\le k\). Applying (1) to \(D_q\) on \(Y\) gives
\[
                         2g(Y)-2+k\le k-\theta .
\]
Here and below, first take the sequence limit for fixed \(\eta\), then let \(\eta\) tend to zero.
Each excluded set on a curve is finite.
Thus \(g(Y)=0\), \(\theta\le2\) and \(3k/4<\theta\) by (4).
So \(k\) is one or two. The rational point identifies \(Y\) with the projective line.

## 4. A calculation with square roots

Consider three pairwise nonproportional complex binary forms of degree \(d\) with no common zero.
Let \(S\) be the points where some form has a simple zero.
Let \(U\) be the points outside \(S\) where some form has a zero of order three.
Write \(s=|S|,\ u=|U|\).
Suppose the forms agree at \(k=1\) or \(2\) distinct points with common contact order \(m\ge1\), as in section 3.
Then
\[
             km\le d/2\quad\text{or}\quad 4k(m-1)\le3d-12+3s+u.      \tag{5}
\]

**Proof.** Write \(f_i\) for the forms in a common local frame.
Choose square roots \(y_i=\sqrt{f_i}\) locally away from the zeros.
Take the determinant
\[
 W=\det\begin{pmatrix}y_0&y_1&y_2\\y_0'&y_1'&y_2'\\y_0''&y_1''&y_2''\end{pmatrix}.
\]
Squaring removes all choices of signs.
Multiplying all \(f_i\) by a common unit \(v\) multiplies \(W^2\) by \(v^3\).
Replacing differentiation by \(a\,d/dz\) multiplies \(W^2\) by \(a^6\).
Both statements follow by triangular row operations.
Thus \(W^2\) is a meromorphic section of \(\mathcal O(3d)\otimes K^{\otimes6}\) of degree \(3d-12\).

**Poles.** In a local parameter \(z\), a zero of order \(j\) gives \(y_i=z^{j/2}\) times an analytic unit.
Even orders cause no poles. Odd orders at least five leave both derivatives bounded.
For one odd order, the worst second derivative has order \(-3/2\) for \(j=1\), or \(-1/2\) for \(j=3\).
At most two orders can be odd since the forms have no common zero.
If two are odd, write their leading exponents as \(a\le b\).
When they coincide, subtract a constant multiple of one column from the other to raise the second exponent.
Both expansions use half-integer powers spaced one apart. Nonproportionality prevents identical cancellation.
Thus \(b\ge a+1\).
The two columns lose at most three orders together, so their contribution has order at least \(a+b-3\).
This gives at worst \(-1\) at a simple zero and no pole when \(a\ge3/2\).
Consequently \(W^2\) has total pole order at most \(3s+u\), including shared zeros.

**Contact.** Choose signs giving equal roots there.
Subtract the first column from both others. Their functions vanish to order at least \(m\).
If the determinant is nonzero, cancel equal leading orders again to obtain orders at least \(m,m+1\).
The derivatives cost at most three orders. Thus \(W^2\) vanishes to order at least \(4m-4\).
If \(W\) is nonzero, summing orders proves (5).

### If the determinant vanishes identically

Divide the functions by \(y_0\). The determinant for \(1,v=y_1/y_0,w=y_2/y_0\) vanishes.
Since \(v\) is nonconstant, this gives \((w'/v')'=0\). Hence \(w=a+bv\) for constants \(a,b\).
Neither constant vanishes by nonproportionality.
Squaring shows \(v=(w^2-a^2-b^2v^2)/(2ab)\) is a rational function. So is \(w\).
All three forms have the same parity of order everywhere.
At every point one order is zero, so all are even.
The forms are squares \(V_i^2\) of homogeneous forms of degree \(d/2\).

Make the three \(V_i\) agree at the first contact.
At a second contact some pair must still have the same sign relative to a chosen root.
Use that pair, or any pair for one contact.
Their sum is nonzero at every chosen contact, so their difference vanishes to order at least \(m\) at each.
Its degree is \(d/2\) and it is nonzero. This gives \(km\le d/2\).

### An unconditional test for polynomial formulas

Suppose three distinct degree \(d>0\) polynomials have no roots of multiplicity one.
Let \(e\) be the largest degree of their differences and \(u\) the number of distinct roots of multiplicity three in any polynomial.
If their leading coefficients agree and they have no common root, (5) at infinity gives
\[
             d\le 2e\quad\text{or}\quad d\le 4e-8+u.
\]
Indeed \(k=1,\ m=d-e,\ s=0\). Thus \(d>4e\) needs at least \(d-4e+8\) distinct triple roots.
This is a test over the complex numbers. It uses no arithmetic assumption.

## 5. Counting the primes at those roots

In section 3 the map from the projective line has integral binary forms \(F_i\) of degree \(d\) without a common geometric zero.
Use \(S,U,s,u\) from section 4. Both sets are stable under conjugation and disjoint from \(D_q\).
At coprime parameters \((x,y)\), take \(t=\log\max(|x|,|y|)\), changing the height by \(O(1)\).

Take \(T=S\) or \(S\cup U\) of size \(b\).
Choose a squarefree integral binary form \(V\) cutting out \(T\), or one for the empty set.
Then \(0\le\log|V(x,y)|\le bt+O(1)\), since no coordinate vanishes.
For \(T=S\) put \(M=P_1\). For \(T=S\cup U\) put \(M=P_1P_3\).
I claim
\[
            N^{(1)}(T)\le\tfrac12(\log|V(x,y)|+\log G+\log M)+O(1).
\]
Omit the finitely many primes of bad reduction, primes dividing contents and primes dividing resultants of distinct irreducible factors of the entire product \(F_0F_1F_2\).
At every remaining prime the form values have no common prime factor.
Thus their valuations agree with those of the primitive integer coordinates.
Also distinct irreducible factors cannot both vanish modulo this prime.

If \(p^2\mid V(x,y)\), half its contribution already pays \(\log p\).
If \(p\) divides \(V(x,y)\) exactly once, precisely one irreducible factor vanishes, with valuation one.
That factor has multiplicity one or three in some \(F_i\), as allowed by \(T\).
The corresponding primitive coordinate has that valuation.
Either \(p\mid G\), or the original coordinate still has the same valuation and \(p\mid M\).
This proves the claim even when two forms share a factor.

Apply (1) with \(D_q+T\). The two separate counts bound the union count.
We obtain \(k+b-2\le k-\theta+(b+\lambda+\lim((\log M)/t))/2\), hence
\[
       s\le4-2\theta+\lambda+\rho_1,\qquad
       s+u\le4-2\theta+\lambda+\rho_1+\rho_3 .
\]
Since \(km\ge m\theta>3d/4\), (5) gives
\[
  4k(m-1)\le3d-12+2s+(s+u)\le3d-6\theta+3\lambda+3\rho_1+\rho_3.
\]
By (4), this would require
\[
                  4(m-1)(k-\theta)+2\theta<0 .
\]
This is impossible. It proves (A) subject to (1).

## 6. A smaller problem that would settle the question

Assume (1). If \(\alpha_3<1/4\), the following three complex polynomials must exist.

They are distinct, of the same degree \(D\), with nonzero constant terms. Every root has multiplicity at least two.

Their first \(m\) coefficients agree at each end. In symbols, \(F_i-F_0=z^m Q_i\), with \(\deg Q_i\le e=D-2m\).
At each end \(m\) is the minimum vanishing order of the pairwise differences. At infinity use the reversed polynomials \(z^D F_i(1/z)\).

Their degrees and number \(u\) of distinct roots of multiplicity exactly three in at least one polynomial obey
\[
           4e<D\le5e-2,\quad D-e=2m,\quad u\ge D-4e+4.             \tag{6}
\]
They may share roots. The smallest allowed pair is \((e,D)=(3,13)\), with \(m=5\) and \(u\ge5\).
For this pair the polynomials can differ only in coefficients of \(z^5,z^6,z^7,z^8\).
These are necessary conditions. I have no such example. Excluding them in every degree would suffice.

### From integers to polynomials

Choose an infinite powerful sequence with \(H\le C^{1/4-\delta}\) for some \(\delta>0\).
Repeat sections 2 and 3 without the prime penalties in (3) and (4).
Here \(R^2\le ABC\) and \(4\nu\ge(3+4\delta)L\), giving the positive margin \(4\delta(d+\lambda)\) in the limit. No condition on \(P_3\) is needed.
Thus \(k=1,2\), \(0<\theta\le k\), \(km\le d\), and
\[
                       4m\theta>3(d+\lambda).
\]
In section 5 use only \(T=S\). A prime dividing \(G\) divides it at least twice, since each entry is powerful.
So the count costs at most \(\tfrac12\log|V(x,y)|+\tfrac14\log G+O(1)\).
This gives \(s\le4-2\theta+\lambda/2\).

Let \(u_0=|U|\) before changing the forms. By (5),
\[
       u_0>2k+(4m-6)(k-\theta)+3\lambda/2 .
\]
If \(m=1\), the right side is positive, yet \(d<4k/3\le8/3\) excludes a triple root.
For \(m=2,k=1\), we again have \(d<3\).
For \(m=2,k=2\), the degree is at most five, allowing at most three distinct triple roots across all forms.
This contradicts \(u_0>4\). Thus \(m\ge3\).

### Removing simple roots

Set \(a=\max(0,s-(4-2k))\). We have \(a\le2(k-\theta)+\lambda/2\).
Consequently
\[
         4km>3d+3\lambda+4m(k-\theta)\ge3(d+2a).
\]
Choose \(a\) points of \(S\). Multiply all three forms by the square of a product of linear factors at these points.
The new degree is \(d+2a\). This removes simple zeros there, creates none, and preserves contact orders.

If \(k=2\), no simple zeros remain. Use a linear change sending the contacts to zero and infinity.
If \(k=1\), at most two points with simple zeros remain.
Choose two distinct points containing them and avoiding the contact.
Take a degree two map branched at these two points.
For instance, follow \(z\mapsto z^2\) by a fractional linear map sending zero and infinity to the chosen points.
Pulling back doubles the orders at the chosen points.
The contact splits into two contacts of order \(m\). Send these to zero and infinity.

In either case \(D=2(d+2a)/k\) and \(8m>3D\). Dehomogenize.
All constant and leading coefficients are nonzero and agree across the three polynomials.
Their pairwise differences have orders at least \(m\) at both ends.
Thus \(e=D-2m\ge0\), and \(8m>3D\) says \(D>4e\).

### Two degree restrictions

The determinant in section 4 still works with shared roots here.
If all three orders are odd, each is at least three, and the total loss from derivatives is at most three.
With one or two odd orders the earlier proof applies.
If the determinant vanishes identically, cancel the common factor before the square argument.
It is nonzero at the contacts. This would give \(2m\le D/2\), which is impossible.
Hence \(8m-8\le3D-12+u\), or \(u\ge D-4e+4\).

The next calculation gives \(D\le5e-2\). Both degree restrictions are unconditional.

### When a polynomial example gives actual integers

Suppose instead we start with three pairwise nonproportional rational binary forms of degree \(D\), with no simple zeros.
Assume they agree at a real quadratic irrational \(\xi\) with nonzero common value and contact order \(m\).
Its conjugate gives the other contact. Clear denominators together and choose a common sign giving positive values near \((\xi,1)\).

Take infinitely many rational approximations \(|p/q-\xi|<q^{-2}\) with \(q>0\), by the box argument in one dimension.
Evaluate the forms at \((p,q)\).
Multiply all values by a fixed square containing every prime dividing any form's content.
Each nonconstant irreducible factor occurs at least twice, so all values are powerful.
They are eventually positive and distinct, since nonzero differences have only finitely many roots.
The largest value is comparable to \(q^D\), and the width is \(O(q^{D-2m})\) by the contact order.
Thus \(D=13,m=5\) would give \(\alpha_3\le3/13<1/4\) unconditionally.
A complex example alone would not ensure these rationality conditions.

### The second calculation

In local coordinates, define \(Q_i(U)=(f_i'-Uf_i)^2/f_i\).
Write the coefficients of \(Q_1-Q_0\) as \((a,b,c)\) in descending order. Use \((x,y,w)\) for \(Q_2-Q_0\).
Their quadratic resultant is
\[
                 R_*=(aw-xc)^2-(ay-xb)(bw-yc).
\]
Changing all functions to \(vf_i\) replaces each quadratic by \(vQ_i(U-v'/v)\).
Changing the derivative to \(r\,d/dz\) gives \(r^2Q_i(U/r)\).
Thus \(R_*\) gains factors \(v^4,r^4\), respectively.
It has degree \(4D-8\) as a section of \(\mathcal O(4D)\otimes K^{\otimes4}\).
There are no poles since \(f_i'^2/f_i\) is regular at every zero of order at least two.

At each contact translate \(U\) by \(h=f_0'/f_0\).
For \(g=f_1-f_0\), the first row becomes
\[
       \left(g,-2(g'-hg),(g'-hg)^2/f_1\right).
\]
The second uses \(\ell=f_2-f_0\) instead.
Row entries have orders at least \(m,m-1,2m-2\).
In \(ay-xb=-2(g\ell'-\ell g')\) the terms of order \(2m-1\) cancel.
The remaining two minors have orders at least \(3m-2,3m-3\).
Thus \(R_*\) has order at least \(5m-3\) at each contact.

Suppose it vanished identically.
The rows cannot be proportional as functions.
Proportionality of the first two columns would give \(\ell=c_0g\) for a constant \(c_0\ne0,1\).
Proportionality of the last column would then require \(f_2=c_0 f_1\), a contradiction.
Here \(g'-hg\) is nonzero because \(f_1/f_0\) is nonconstant.

It follows that \(ay-xb\) is nonzero. Otherwise \(aw-xc=0\) also, forcing proportionality.
The common root of the two quadratics therefore lies in the rational function field, by eliminating the leading term.
There the three \(Q_i\) have a common nonzero value.
A zero value would force identical logarithmic derivatives.
Hence each ratio
\[
                 f_i/f_j=\left((f_i'-Uf_i)/(f_j'-Uf_j)\right)^2
\]
is a square. Cancel the common factor and use section 4 to get the same impossible inequality \(2m\le D/2\).

Thus \(2(5m-3)\le4D-8\), giving \(D\le5e-2\).
Combining this with \(D>4e\) requires \(e\ge3\) and \(D\ge13\).

**Smallest case.** If the reduction produces \(D=13\), then \(k=2\) by parity.
The two contacts exhaust the zeros of \(R_*\) since \(2(5m-3)=4D-8\).
At an added common zero all orders are at least two. Both leading and linear coefficients vanish and the constant terms are regular, forcing another zero of \(R_*\).
Thus \(a=0\) in the reduction. Before changing coordinates we already have rational forms with the required quadratic contact.

**Why the lower endpoint is strict.** If \(\alpha_3\le1/5\), choose the initial sequence tending to that limit.
Then \(5m\theta\ge4(d+\lambda)\).
We have \(2m=D-e>3e\ge9\), hence \(m\ge5\).
Using \(a\le2(k-\theta)+\lambda/2\) now gives
\[
  5km\ge4d+4\lambda+5m(k-\theta)\ge4(d+2a).
\]
Thus \(10m\ge4D\), contrary to \(10m\le4D-2\) above.
This proves the conditional strict lower bound.

## 7. A general formula for fixed multipliers

Fix an integer \(b\ge2\) and positive integer multipliers \(c_1,\ldots,c_r\), with \(r\ge2\).
Consider groups \(c_i x_i^b\) for independent positive integer choices of \(x_i\).
Require the resulting numbers to be distinct.
Write \(C\) for the largest and \(H\) for the width.

Assume first that no ratio \(c_i/c_j\) for \(i\ne j\) is a rational \(b\)-th power.
Define \(\ell+1\) as the dimension over the rationals of the span of the real numbers \(c_i^{-1/b}\).
Then \(\ell\ge1\) and
\[
           \boxed{\liminf_{C\to\infty}\frac{\log H}{\log C}
                 =1-\frac{1+1/\ell}{b}.}
\]
This covers fixed multipliers. There is no uniformity claim as multipliers vary.

**Proof.** Divide the numbers spanning the space by \(c_r^{-1/b}\).
Among the resulting \(\alpha_i=(c_r/c_i)^{1/b}\) choose a basis \(1,\beta_1,\ldots,\beta_\ell\).
A group beating the exponent by a fixed \(\delta>0\) has all entries comparable to \(C\).
Set \(q=x_r\). Factoring differences of \(b\)-th powers gives
\[
             |q\alpha_i-x_i|=O(H/q^{b-1})=O(q^{-1/\ell-b\delta}).
\]
Apply Schmidt's corollary from section 1 to the \(\ell\) selected ratios. This proves the lower bound.

For the other direction, the box argument produces unbounded \(q\) and integers \(p_j\)
with \(|q\beta_j-p_j|\le q^{-1/\ell}\).
Express all \(\alpha_i\) in the basis with rational coefficients.
Replace \(1,\beta_j\) by \(q,p_j\) in each expression, then multiply by a fixed common denominator \(M\).
The resulting \(x_i\) are integers with \(x_r=Mq\) and \(x_i=Mq\alpha_i+O(q^{-1/\ell})\).
They are eventually positive. The ratio assumption prevents equal entries.
Expanding the powers gives \(H=O(q^{b-1-1/\ell})\), as required.

**Repeated classes.** If a pair has a rational \(b\)-th power ratio, the answer becomes \(1-1/b\).
For a narrow group, the two positive \(b\)-th roots are comparable to \(C^{1/b}\).
They lie on one fixed lattice and differ by at least its positive step.
Thus the entries differ by at least a constant times \(C^{1-1/b}\).
The same bound holds when \(H\ge C/2\).
For the upper bound, choose each \(x_i\) within \(r\) of \(T c_i^{-1/b}\) for a large real \(T\).
Each earlier entry forbids at most one integer, so we can avoid ties.
All entries equal \(T^b+O(T^{b-1})\).

## 8. How often do close groups occur?

Fix \(r\ge2\) distinct positive squarefree parts \(b_i\), using each once.
Put \(n=r-1\), \(\beta=(r-2)/(2(r-1))\).
Choose \(0<\delta<1/(2n)\). Fix a nonzero real or complex polynomial \(F\) in \(r\) variables, possibly constant.
Count increasing powerful groups of these parts with
\[
           X\le C\le2X,\qquad H\le W=X^{\beta+\delta},\qquad
           F(X_1,\ldots,X_r)\ne0.
\]
Write \(N(X)\) for their number. Then, without (1),
\[
   \boxed{N(X)\sim K X^{(r-1)\delta},\qquad
          K=\frac{r}{2^r\sqrt{\prod_i c_i}}\int_1^2 t^{-r/2}\,dt.}             \tag{7}
\]
Use \(c_i=b_i^3\) for powerful integers, or \(c_i=b_i^5\) when also forbidding exponents three.
The ratio of the two sides tends to one. The error need not be uniform in the parts or \(F\).

Every allowed entry has a unique form \(c_i x_i^2\) with \(x_i\) a positive integer.
Indeed each odd exponent must be at least three, or five in the second case.
Distinct parts prevent ties and recover the labels after sorting.

### A fine lattice in the relevant coordinates

Let \(Q=\sqrt{X/c_r}\), \(\eta=2\delta\), \(B=Q^{-1/n+\eta}\), \(\alpha_i=\sqrt{c_r/c_i}\) for \(i<r\).
Apply the invertible real linear map
\[
 T(q,x_1,\ldots,x_n)=\left(q/Q,\ ((q\alpha_i-x_i)/B)_{i=1}^n\right)
\]
to all integer vectors, writing \(q=x_r\).
The resulting lattice has fundamental volume \(1/(QB^n)=Q^{-n\eta}\).

For each fixed \(a\) with \(n\eta/(n+1)<a<\eta\), distinct images have distance at least \(Q^{-a}\)
in the maximum norm for sufficiently large \(Q\).
Otherwise take a nonzero difference vector with smaller image.
If \(q=0\), the bound forces every \(x_i=0\).
After a possible sign change, \(1\le q\le Q^{1-a}\) and
\[
         \max_i|q\alpha_i-x_i|<Q^{-1/n+\eta-a}< q^{-1/n-\sigma}
\]
for a sufficiently small fixed \(\sigma>0\), since \(a(1+1/n)>\eta\).
Schmidt's corollary from section 1 bounds \(q\).
No bounded positive \(q\) can give errors tending to zero. This proves separation.

### Why the cell sizes tend to zero

For any small fixed \(\gamma>0\), the box \([-\gamma,\gamma]^{n+1}\) contains at least a constant times \(Q^{n\eta}\) images.
Indeed, divide each fractional-part axis into \(\lceil1/(\gamma B)\rceil\) intervals.
Use the multiples \(j\alpha_i\) with \(0\le j\le\lfloor\gamma Q\rfloor\).
A busiest box contains at least a constant times \(QB^n=Q^{n\eta}\) multiples.
Subtract the first one from each, along with the corresponding integer parts.

These images span the full space. Otherwise they lie in a subspace of dimension at most \(n\).
Disjoint balls of radius \(Q^{-a}/3\) in that subspace give \(O(Q^{na})\) points.
This is too few since \(a<\eta\).
Choose \(n+1\) independent images there.
Expand any real vector in this basis and round each coefficient to the nearest integer.
The resulting lattice point lies within \((n+1)\gamma/2\) in the maximum norm.
Since \(\gamma\) was arbitrary, the largest distance to the lattice tends to zero.

Assign each point of space to its nearest lattice point in Euclidean distance, ignoring ties of measure zero.
The resulting cells have diameter tending uniformly to zero, by equivalence of norms.
Each cell has the fundamental volume. Indeed the cells tile by translations, so integrating the sum of their indicators
over one fundamental parallelepiped gives both volumes.

### Comparing the count with volume

In transformed coordinates write \(s=q/Q,\ z_i=(q\alpha_i-x_i)/B\).
Use the real region of positive roots with the range and width bounds above.
Ignore \(F\) for now. This region stays in a fixed bounded box.
All roots are comparable to \(Q\), and factoring differences gives errors \(O(W/Q)=O(B)\).

Write \(y_i=c_i x_i^2\). We have \(y_r=Xs^2\) and for \(i<r\)
\[
 \frac{y_i-y_r}{W}
   = -2c_i\alpha_i s z_i\,\frac{QB}{W}+c_i z_i^2\,\frac{B^2}{W}.
\]
Here \(QB/W=c_r^{-(\beta+\delta)}\), while \(B^2/W\to0\).
Thus the scaled differences converge uniformly on the box to polynomials.
The range condition tends to \(1\le s^2\le2\) with \(s>0\).
The width condition compares the largest and smallest scaled differences, including zero.
The limiting equalities for their pairwise differences of magnitude one, and for either range endpoint, have measure zero.
Each is the zero set of a nonzero polynomial, by univariate root counting and integration.
Away from these sets and \(s=0\), region membership stabilizes locally.

### The constant and the polynomial exclusion

The union of cells centered in the region therefore differs from the region by volume \(o(1)\).
Indeed, at almost every fixed point the two membership indicators eventually agree, and all lie in a bounded box.
This proves that the count times the fundamental volume equals the transformed volume up to \(o(1)\).
Since the map \(T\) has determinant of absolute value equal to that volume per cell,
the count equals the original real volume up to \(o(Q^{n\eta})\).

A fixed polynomial exclusion changes only the error.
In transformed coordinates multiply \(F\) on the entries \(y_i\) over all permutations.
This polynomial is nonzero and of bounded degree.
The map \(T\) is invertible, and substituting nonzero multiples of distinct squared variables preserves nonzero polynomials.
Normalize its coefficient vector to length one.
Every subsequence has a further subsequence converging in coefficients to a nonzero polynomial.
Its real zero set has measure zero, since its real or imaginary part is a nonzero real polynomial.
The cells centered at its varying zeros in the box occupy volume tending to zero along that further subsequence.
Indeed, outside the limiting zero set the polynomials stay nonzero in a neighborhood, while cell diameters shrink.
Bounded convergence gives the assertion. This argument applies along every subsequence.
Removing all such zeros can only overestimate the loss from testing the sorted entries.

To compute the original volume, use \(y_i=c_i x_i^2\).
The volume element for positive roots is
\[
             \frac{\prod_i y_i^{-1/2}}{2^r\sqrt{\prod_i c_i}}\,dy_1\cdots dy_r .
\]
There are \(r\) choices for the largest entry \(Y\in[X,2X]\), ignoring ties of measure zero.
Every other entry ranges over \([Y-W,Y]\).
Since \(W=o(X)\), the product in the numerator equals \(Y^{-r/2}(1+o(1))\) uniformly.
Integration gives
\[
     \frac{r W^{r-1}}{2^r\sqrt{\prod_i c_i}}
                \int_X^{2X} Y^{-r/2}\,dY\,(1+o(1))=K X^{(r-1)\delta}(1+o(1)).
\]
As \(Q^{n\eta}\) is a constant times \(X^{(r-1)\delta}\), this proves (7).

### What this settles when the primes can change

For a fixed \(r\), allow all powerful integers and write
\[
  \alpha_r(F)=\liminf_{\substack{C\to\infty\\ F(X_1,\ldots,X_r)\ne0}}
            \frac{\log H}{\log C}.
\]
Equation (7) gives \(\alpha_r(F)\le\beta\) for every fixed nonzero polynomial \(F\).
Take arbitrarily small \(\delta>0\) in (7).

Assume (1) for the variety in section 2.
For each fixed \(\eta>0\) rational, some nonzero homogeneous polynomial \(F\) vanishes on the proper exceptional set in (2).
That estimate with \(b=2\) gives \(\alpha_r(F)\ge\beta-\eta/(r-1)\) for \(r\ge3\).
For \(r=2\), the integer width already gives the lower bound zero. Thus
\[
                  \boxed{\sup_{F\ne0}\alpha_r(F)=\frac{r-2}{2(r-1)}.}
\]
For triples this value is exactly \(1/4\). The original question asks for \(\alpha_3(1)\), without exclusions.
The two can differ if exceptionally close triples accumulate on special curves.

### An exact numerical check of the counting formula

Take \(r=3\), parts \(1,2,3\), and no polynomial exclusion.
Thus the entries have forms \(q^2,8a^2,27b^2\), and \(K=0.01494664448\ldots\).
I tested two widths. The first is \(X^{1/3}\), the second \(X^{5/12}\).
The corresponding predictions are \(KX^{1/6}\) and \(KX^{1/3}\).
Each row shows the exact count followed by its prediction for both widths.

\[
\begin{array}{c|rr|rr}
 X & \multicolumn{2}{c|}{X^{1/3}} & \multicolumn{2}{c}{X^{5/12}}\\
 &\text{Count}&\text{Prediction}&\text{Count}&\text{Prediction}\\ \hline
 2^{12}&0&0.060&0&0.24\\
 2^{18}&0&0.120&0&0.96\\
 2^{24}&0&0.239&3&3.83\\
 2^{30}&1&0.478&14&15.31\\
 2^{36}&2&0.957&57&61.22\\
 2^{42}&3&1.913&242&244.89\\
 2^{48}&4&3.826&986&979.54
\end{array}
\]

The programs **count.py** and **count-wider.py** enumerate every \(q^2\) in \([X-\lfloor W\rfloor,2X]\).
The other candidates lie within \(\lfloor W\rfloor\) on either side.
Their consecutive gaps exceed \(2\lfloor W\rfloor\) in these ranges, leaving at most one candidate per multiplier.
Indeed, for \(c x^2\ge X-2\lfloor W\rfloor\), the next gap is \(c(2x+1)>2\lfloor W\rfloor\) for \(c=8,27\) here.
The programs check the first two ranges separately by direct enumeration of all combinations.
The small counts at the narrower width illustrate how little a single finite range can tell us.

### An unconditional lower bound with all primes allowed

The count also gives a quantitative result with no restriction on the squarefree parts.
Keep \(r,\delta,W,X\) as in section 8 and write \(N_{\rm all}(X)\) for the number of powerful groups with \(X\le C\le2X\) and \(H\le W\).
One can also keep any fixed polynomial exclusion from (7). Then
\[
  \liminf_{X\to\infty}\frac{N_{\rm all}(X)}{X^{(r-1)\delta}}\ \ge\
  \frac{r}{2^r}\left(\int_1^2 t^{-r/2}\,dt\right)
  \sum_{\substack{b_1<\cdots<b_r\\ b_i\ {\rm squarefree}}}
                (b_1\cdots b_r)^{-3/2}.                         \tag{8}
\]
Indeed, first restrict all parts to be at most a fixed integer \(M\).
The separate lists in (7) count disjoint groups since the squarefree parts are unique.
Sum these finitely many formulas before taking the limit in \(X\).
Now let \(M\) tend to infinity. The sum converges by comparison with the \(r\)-th power of \(\sum_{b\ge1} b^{-3/2}\).

This argument needs no uniform error in (7). It only gives a lower bound.
A matching upper bound would require control of groups with growing parts.

### The value for three entries

For \(j=1,2,3\) put \(S_j=\sum_{b\ {\rm squarefree}}b^{-3j/2}\).
Then \(S_j=\zeta(3j/2)/\zeta(3j)\), where \(\zeta(s)=\sum_{n\ge1}n^{-s}\) for \(s>1\).
This follows by writing each positive integer uniquely as a squarefree part times a square.
Expand the cube of \(S_1\) and remove repeated indices.
The right side of (8) for triples is
\[
 K_{\rm all}=
 \frac{3}{4}(1-1/\sqrt2)\,
 \frac{S_1^3-3S_1 S_2+2S_3}{6}
 \ \approx\ 0.17083064.
\]
Thus for each fixed \(1/4<\gamma<1/2\), the number of powerful triples of width at most \(W=X^\gamma\)
in this range is at least \((K_{\rm all}-o(1))W^2/\sqrt X\).
This counts every qualifying choice of three numbers, including nonconsecutive triples.
The argument gives no conclusion at the endpoint \(\gamma=1/4\).

## 9. Examples and checks

For section 1, use \(b_r=1\). List the remaining squarefree parts first.
Each example uses the first repeated box in the construction.
Every prime occurs either an even number of times or at least five times.

**Three numbers.** With parts \(2,3,1\) and \(N=64\), the construction gives \(q=577\).
\[
      243\cdot37^2=332667,\quad 32\cdot102^2=332928,\quad 577^2=332929.
\]
The width is \(262\). The final two numbers differ by one.

**Four numbers.** With parts \(2,3,5,1\) and \(N=32\), it gives \(q=7716\).
\[
                 59512500,\quad59535872,\quad59536656,\quad59541075.
\]
The width is \(28575\).

**Five numbers.** With parts \(2,3,5,6,1\) and \(N=16\), it gives \(q=2291\).
\[
            5248681,\quad5248800,\quad5250987,\quad5253125,\quad5256576.
\]
The width is \(7895\). Individual examples need not come close to the limiting exponent.

### Reproducing the finite checks

Run **verify.py** beside **resultant.py** with Python 3 and SymPy 1.14.0.
The program uses integer square roots to index boxes exactly.
It verifies the factorizations, inequalities for each approximation and widths.
It also checks transformation rules for the two determinants and symbolic rearrangements in sections 5 and 6.

The tests cover 1,060 local power series examples for zeros and poles.
They include shared roots. They check contact orders from one through eighty for the first determinant.
The program lists the first degree pairs allowed by (6).
The recorded output is in **verify.txt**.

A second enumeration in **recount.py** starts from \(27b^2\) and checks nearby squares and eight times squares.
It confirmed all fourteen counts. The two tables ending in **largest.csv** contain every hit from the final ranges.

These computations test algebra and examples. They cannot establish an infinite lower bound.
This draft makes no priority claim. It has no human referee or formal proof certificate.
The unrestricted value of \(\alpha_3\) remains unresolved here.
