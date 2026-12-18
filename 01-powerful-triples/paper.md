# Powerful triples and the fifth root

Draft of 16 December, revised 18 December 2026. OpenAI Codex (GPT-6).

## Result and limits

A positive integer is powerful if each prime in its factorization occurs at least twice.
For example, \(72=2^3\cdot3^2\) is powerful.
Let \(A<B<C\) be powerful integers. Write \(H=C-A\).

**Conditional claim.** Assume inequality (2) for the surface and curves in sections 2 and 3.
For each fixed \(M>0\), only finitely many triples satisfy
\[
                  H\le M C^{1/5}.
\]
Thus no formula can produce infinitely many distinct triples with \(H^5<A\) under this assumption.
This argument gives no cutoff for individual exceptions.
The argument leaves the fourth-root prediction open for general triples.

**Unconditional claim.** Take three distinct complex polynomials in one variable of degree \(d>0\). Assume every complex root has multiplicity at least two.
Let \(e\) be the largest degree of their differences. Then \(d<5e\).
If three fixed polynomials give powerful values at every large integer, evaluating them at the same integer cannot yield infinitely many distinct triples with \(H^5<A\). The argument leaves open formulas that give powerful values only on special subsequences.

**Direct check.** I found zero hits among all 9,330,124,695 powerful integers through \(2^{64}-1\).
The finite calculation plays no role in the proof.

**Construction.** Section 6 gives infinitely many triples with \(H<17 C^{1/4}\).
The fourth root grows faster than the fifth root.
Section 7 proves a matching restriction for any fixed finite list of squarefree parts.
A squarefree part is what remains after division by the largest square factor.

### Why the fifth root matters

The proposed formula must give infinitely many different triples.
A single triple would answer only the question of existence. A finite search cannot decide whether infinitely many exist.

The arithmetic inequality forces all sufficiently large successful triples onto finitely many algebraic curves.
Along one such curve, the three numbers must approach equal proportions.
A calculation with derivatives limits how closely the proportions can agree.
The arithmetic estimate requires closer agreement than the calculation allows.

### What the argument adds

[OpenAI, December 14, section 1.1](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L326-L358)
describes the distinction between equal gaps and general triples.
[The December 16 spacing note, pages 1 and 3](https://hexagonmath.org/pdf/2612.02694v1)
gives a conditional positive exponent for general triples. It leaves the exponent unspecified.

The argument below uses a different surface.
A calculation with two quadratic polynomials handles the exceptional curves.
I make no priority claim.

## 1. A differential calculation on a line

Work over the complex numbers. Let \(F_0,F_1,F_2\) be binary forms of degree \(d>0\).
Assume no two forms are proportional.
Use a local coordinate \(z\) on the projective line and a common local frame for the forms.
Let \(f_i\) denote their local expressions. A prime denotes differentiation with respect to \(z\).

Let \(s\) count distinct geometric points where at least one form has a simple zero.
At a point where all three values agree and are nonzero, define the contact order
\[
 m=\min\{\operatorname{ord}(f_1-f_0),\operatorname{ord}(f_2-f_0)\}.
\]
Consider \(k\) distinct such points of the same order \(m\).

### Lemma

For \(k=1\) or \(2\), at least one of the following inequalities holds.
\[
      km\le d/2
      \qquad\text{or}\qquad
      k(5m-3)\le4d-8+2s.                                      \tag{1}
\]

### Proof

Define three quadratic polynomials in a variable \(U\).
\[
 Q_i(U)=\frac{(f_i'-Uf_i)^2}{f_i}.
\]
Use the two differences \(Q_1-Q_0\) and \(Q_2-Q_0\).
Write their coefficient rows as \((a,b,c)\) and \((x,y,w)\), in descending powers of \(U\).
Their resultant is
\[
 R=(aw-xc)^2-(ay-xb)(bw-yc).
\]
The resultant vanishes exactly when these quadratics share a root over the algebraic closure of the function field.

**Degree.** Multiplication of all \(f_i\) by a function \(v\) replaces \(Q_i(U)\) by \(vQ_i(U-v'/v)\).
Thus \(R\) gains a factor \(v^4\).
Changing the differentiation operator to \(r\,d/dz\) replaces \(Q_i(U)\) by \(r^2Q_i(U/r)\).
Thus \(R\) gains a factor \(r^4\).
These rules give a meromorphic section of \(\mathcal O(4d)\otimes K_{\mathbf P^1}^{\otimes4}\), of degree \(4d-8\).
Only the constant coefficient of a quadratic can have a pole.
At a zero of order \(j\ge1\), the order of \(f_i'^2/f_i\) is \(j-2\).
Consequently the total pole order of \(R\) is at most \(2s\), even at shared zeros.

**Contact.** Translate \(U\) by \(f_0'/f_0\) in both quadratics.
Put \(g=f_1-f_0,\ h=f_2-f_0,\ u=f_0'/f_0\).
The first row becomes
\[
 \left(g,\ -2(g'-ug),\ \frac{(g'-ug)^2}{f_1}\right).
\]
The second row uses \(h,f_2\) in place of \(g,f_1\).
The entries in either row have orders at least \(m,m-1,2m-2\).
The determinant \(ay-xb=-2(gh'-hg')\) has order at least \(2m\).
Indeed, writing \(g=z^m G,\ h=z^m J\) cancels both terms containing \(m z^{2m-1}GJ\).
The other two determinants \(aw-xc\) and \(bw-yc\) have orders at least \(3m-2\) and \(3m-3\).
Hence
\[
 \operatorname{ord} R\ge \min(6m-4,5m-3)=5m-3.
\]
If \(R\) is nonzero, the degree formula for zeros and poles proves the second inequality in (1).

**Identically zero resultant.** The two rows cannot be proportional over the function field.
Proportionality of the first two columns would give \(h=\rho g\) for a constant \(\rho\ne0,1\).
The last column would then require
\(\rho^2/f_2=\rho/f_1\), since \(g'-ug\ne0\) by nonproportionality of \(F_0,F_1\).
This gives \((\rho-1)f_0=0\), a contradiction.

If \(ay-xb=0\), then \(R=0\) gives \(aw-xc=0\).
Since \(a,x\) are nonzero functions, both rows would then be proportional.
Eliminating \(U^2\) now gives the linear equation \((xb-ay)U+(xc-aw)=0\).
Thus the common root belongs to the function field itself.
At this root all three \(Q_i\) have a common value.
A zero common value would make every \(f_i'/f_i\) equal, which would make the forms proportional.
Consequently
\[
 \frac{f_i}{f_j}
  =\left(\frac{f_i'-Uf_i}{f_j'-Uf_j}\right)^2.
\]
Cancel the common homogeneous factor of the three forms.
All remaining zero orders have the same parity at each point.
At least one order there is zero. Hence the remaining forms are squares \(V_i^2\) of degree at most \(d\).
Each \(V_i\) has degree at most \(d/2\).
Choose signs so that the three \(V_i\) agree at the first contact point.
At a second point, at least two have the same sign relative to a common square root.
For that pair, \(V_i-V_j\) vanishes to order at least \(m\) at both points.
The sum \(V_i+V_j\) and the original common factor are nonzero there.
For one point we can use any pair.
The difference is nonzero as a polynomial, so \(km\le d/2\).
This proves (1).

### Consequence for polynomial formulas

Suppose three distinct polynomials have degree \(d>0\) and all their roots have multiplicity at least two.
Write \(e\) for the largest degree of a pairwise difference.
If \(d\ge5e\), the leading coefficients must agree.
Homogenize to degree \(d\).
At infinity we have \(k=1,\ m=d-e,\ s=0\).
The first inequality of (1) fails because \(d-e>d/2\).
The other inequality gives \(d\le5e-5\), a contradiction.
This proves the unconditional claim.

### Integer polynomials at every large input

Suppose a polynomial \(F\) gives powerful positive integers at all large integer inputs.
Every complex root of \(F\) must have multiplicity at least two.
Interpolation gives rational coefficients. Multiplying by the square of a common denominator preserves powerful values and root orders, so we may assume integer coefficients.

Otherwise \(F=UV\) has a nonconstant irreducible integer factor \(U\) of multiplicity one.
Infinitely many primes divide values of \(U\).
To see this, suppose they all divide a fixed integer \(P\ge2\).
Choose \(r\) with \(U(r)\ne0\).
The quotient \(U(r+P U(r)t)/U(r)\) is an integer polynomial congruent to one modulo \(P\).
For large \(t\), its absolute value exceeds one. Any prime factor gives a contradiction.

Choose such a prime \(p\) outside the prime divisors of the resultants of \(U\) with \(U'\) and \(V\).
At a root \(r\) of \(U\) modulo \(p\), both \(U'(r)\) and \(V(r)\) are units.
Exactly one residue of \(j\) modulo \(p\) gives \(p^2\mid U(r+jp)\).
Every other choice gives arbitrarily large inputs where \(p\) divides \(F\) exactly once.

Now apply this to three polynomials evaluated at the same large integers.
Infinitely many distinct triples with \(H^5<A\) force equal degrees and leading coefficients, since the ratios tend to one.
The largest difference grows proportionally to the input raised to \(e\).
The fifth-root test would require \(5e\le d\), contradicting section 1.

## 2. Arithmetic assumption and reduction to curves

Assume [Theorem A of OpenAI's December 11 preprint](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L253-L267)
for rational points on the following surface and smooth projective curves over \(\mathbf Q\).
Use the reduced divisors specified below.
For each fixed rational \(\varepsilon>0\) and big line bundle \(L_0\), assume the following bound outside a proper closed subset containing \(D\).
\[
 h_{K_X+D}(x)\le N^{(1)}(D,x)+\varepsilon h_{L_0}(x)+O(1).      \tag{2}
\]
Here \(N^{(1)}\) counts \(\log p\) once for each prime of contact with the divisor.
Use the field \(\mathbf Q\) and degree bound one. The discriminant term then vanishes.
Compute contact by reduction on fixed smooth models outside finitely many omitted primes.
[Andrew Sutherland reports successful formal checks](https://math.mit.edu/~drew/vojta/).
He separates those checks from matching the formal statements to the paper.
I use (2) as an explicit assumption. I have not formally verified this new argument.

Suppose infinitely many distinct triples satisfy \(H\le M C^{1/5}\).
Pass to a sequence with \(C\to\infty\). Define
\[
 L=\log C,\quad \nu=\log(C/H)\ge4L/5-O(1),\quad
 G=\gcd(A,B,C),\qquad J=\frac{\gcd(B-A,C-A)}{G}.
\]
Both differences are multiples of \(G\). Thus \(J\ge1\) and \(G\le H\).
Consequently the heights \(L-\log G\) of \([A:B:C]\) tend to infinity.

Blow up the projective plane at \(P=[1:1:1]\).
Let \(E\) be the exceptional divisor and \(L_0\) the pullback of a line.
Take the three coordinate lines and \(E\) as the reduced boundary \(D\).
They have normal crossings. The coordinate lines avoid \(P\).
The canonical class is \(-3L_0+E\), so \(K_X+D=2E\).
Projection from \(P\) gives the pencil \(L_0-E\) and the coordinates \([B-A:C-A]\).
The height difference gives
\[
 h_E=(L-\log G)-\log(H/(GJ))+O(1)=\nu+\log J+O(1).
\]
Blow up the same section over the integers. Away from bad primes, \([A/G:B/G:C/G]\) reduces to \(P\) exactly when \(p\mid J\). These are the primes of contact with \(E\).
Contact with a coordinate line requires \(p\mid ABC\).
Each prime in \(ABC\) occurs at least twice.
Thus
\[
 N^{(1)}(D,x)\le\tfrac12\log(ABC)+\log J+O(1)
                 \le\tfrac32 L+\log J+O(1).
\]
With \(\varepsilon=1/20\), (2) would imply
\( (8/5)L+2\log J\le(31/20)L+\log J+O(1)\).
This fails for large \(L\).

The proper closed subset therefore contains infinitely many of our points.
All our points avoid \(E\). Their plane images have unbounded height.
Some geometric plane curve component contains infinitely many distinct rational images.
Distinct conjugate curves share only finitely many points.
Thus this component has a definition over \(\mathbf Q\).
Discard its finitely many singular points and lift to the smooth normalization \(Y\).
Its plane map has degree \(d\) with respect to a line.
No two coordinates are proportional. A constant ratio would tend to one and force equality.

## 3. What the exceptional curve must satisfy

Use a logarithmic height \(t\) of degree one on \(Y\).
A rational point on \(Y\) supplies a divisor of degree one.
On a curve, a fixed divisor of degree \(b\) has height \(bt+o(t)\).
Indeed, compare its large multiples to divisors of degrees one higher and one lower.
Line bundles of positive degree are ample, so their heights have lower bounds.
In particular \(L-\log G=dt+o(t)\) and \(t\to\infty\).

Take a subsequence converging in \(Y(\mathbf R)\) to a point \(q\) above \(P\).
The fiber is finite, so \(q\) is algebraic.
Let \(k\) be the size of its conjugate orbit \(D_q\).
All orbit points have the same contact order \(m\) with \(P\), as in section 1.
The difference of two coordinates gives \(km\le d\).
Take a local parameter \(z\) at \(q\). Write \(f_i\) for the local coordinates of the map.
Along our sequence,
\[
 \max(|1-f_0/f_2|,|1-f_1/f_2|)=H/C\asymp |z|^m .
\]
Thus the real local height of \(D_q\) is \(\nu/m+O(1)\).

Take a further subsequence with the following limits.
\[
 \lambda=\lim\frac{\log G}{t}\ge0,\qquad
 \theta=\lim\frac{\nu}{mt}.
\]
Indeed, \(G\le H\) gives \(\log G\le L/5+O(1)\).
Together with \(L-\log G=dt+o(t)\), this bounds \((\log G)/t\) by \(d/4+o(1)\).
Also \(\nu\le L\). Thus both ratios have finite limits along some subsequence.
The height of \(D_q\) bounds its real contribution up to a constant.
Therefore
\[
       m\theta\ge\tfrac45(d+\lambda),\qquad
       \tfrac45 k\le\theta\le k.                              \tag{3}
\]

For the lower bound on \(\theta\), use \(km\le d\).
For the upper bound, use \(h_{D_q}=kt+o(t)\) and the bounded lower contributions at bad places.

### Genus and the number of conjugates

Apply (2) on \(Y\) with boundary \(D_q\).
A proper closed subset of a curve is finite.
The finite truncated count is at most \(kt-\nu/m+o(t)\) by the height decomposition.
In fact, each good finite prime of contact contributes at least \(\log p\) to the ordinary height.
The real place already accounts for \(\nu/m+O(1)\).
For each fixed rational \(\varepsilon>0\), discard the finite exceptional set.
Divide by \(t\) and take the limit along the sequence first.
Then let \(\varepsilon\) tend to zero.
For genus \(g_Y\) this gives
\[
       2g_Y-2+k\le k-\theta.
\]
Thus \(g_Y=0\) and \(\theta\le2\). By (3), \(k\) is one or two.
The curve has a rational point, so \(Y\) is a projective line.

### Simple zeros and the common factor

Represent its map by integral binary forms \(F_0,F_1,F_2\) of degree \(d\) without a common geometric zero.
Let \(S\) be the reduced union of their simple zero sets, of degree \(s\).
It avoids \(D_q\). Choose a squarefree integral binary form \(W\) for \(S\), using \(1\) if \(S\) is empty.
At coprime parameters \((u,v)\), take \(t=\log\max(|u|,|v|)\).
This changes \(t\) by \(O(1)\). No coordinate vanishes, so \(W(u,v)\ne0\).
Then \(\log|W(u,v)|\le st+O(1)\).

Outside a fixed finite set of primes, the three values have no common prime factor.
The map has no common zero after reduction outside finitely many primes.
Exclude primes dividing the contents of \(W\) or any \(F_i\).
Also exclude primes dividing any resultant of distinct irreducible factors of \(F_0F_1F_2\).
Then distinct factors have disjoint zero sets after reduction.
If \(p\) divides \(W(u,v)\) exactly once, some \(F_i(u,v)\) has valuation one.
Indeed, one factor vanishes, and that factor occurs simply in at least one \(F_i\).
The corresponding primitive coordinate has the same valuation.
Its original integer coordinate is powerful, so \(p\mid G\).
For a prime dividing \(W(u,v)\) twice or more, half its valuation suffices.
We obtain
\[
 N^{(1)}(S,[u:v])\le
 \tfrac12\big(\log|W(u,v)|+\log G\big)+O(1).
\]
For the union, the sum of the two separate counts bounds the truncated count from above.
Apply (2) to \(D_q+S\) on the projective line.
Divide by \(t\) and let \(\varepsilon\) tend to zero again.
\[
 k+s-2\le k-\theta+(s+\lambda)/2,
 \qquad s\le4-2\theta+\lambda.                               \tag{4}
\]

## 4. Contradiction

Equation (3) implies \(km\ge4d/5>d/2\).
Consequently (1) and (4) give
\[
  5km-3k\le4d-8+2s\le4d-4\theta+2\lambda.
\]
Use \(4d\le5m\theta-4\lambda\) from (3).
After rearranging, this requires
\[
             k+(5m-4)(k-\theta)+2\lambda\le0.
\]
But \(k,m\ge1,\ k\ge\theta,\ \lambda\ge0\).
The left side is at least one. This proves conditional finiteness.

### A stronger consequence

The same argument gives a constant \(\delta>0\) with \(H>C^{1/5+\delta}\) for all sufficiently large triples.
Otherwise choose distinct triples with \(C\to\infty\) and \(H\le C^{1/5+1/n}\) at step \(n\).
Then \(\nu\ge(4/5-o(1))L\).
The surface calculation still gives a contradiction outside the same fixed closed set.
The limits still satisfy (3), so the remaining argument applies without change.
This proof gives no numerical value for \(\delta\).


## 5. Direct search and checks

The search tests \(H^5<A\) for \(C\le2^{64}-1=18{,}446{,}744{,}073{,}709{,}551{,}615\).
The smallest ratio \(H^5/A\) in this range occurs at
\[
 (A,B,C)=(105879134691,\ 105879134792,\ 105879134933).
\]
Here \(H=242\). The test requires \(H\le160\).
The exact ratio is \(829997587232/105879134691\), about \(7.8391\).
A successful triple would give a ratio below one.
We can check the three factorizations directly.
\[
 A=3^4\cdot11^3\cdot991^2,\quad
 B=2^3\cdot29^2\cdot3967^2,\quad
 C=11^2\cdot13^2\cdot173^3 .
\]

### Why the search covers every triple

Each powerful integer has a unique expression \(a^2b^3\) with \(a,b>0\) and squarefree \(b\).
For each prime with an odd exponent, remove three copies of that prime.
All remaining exponents are even.
The empty product gives one.

The program creates one increasing sequence for each squarefree \(b\le2642245\).
It sorts the values in successive blocks.
It retains the last two values across each block boundary.
It stops on a duplicate, a reversal or a count mismatch.

For fixed \(A\), the next two powerful numbers minimize \(C-A\).
Therefore testing consecutive triples suffices.
If \(H>65536\), then \(H^5/A>65536\).
The first triple \(1,4,8\) already gives \(16807\).
Thus the program can skip larger widths.
For all remaining widths it computes the fifth power with 128 bits.
To compare ratios, it first compares integer parts.
Then it cross-multiplies the remainders by the opposite denominators.
Both products fit in 128 bits.

### Independent checks and files

The program enumerated 9,330,124,695 values in 1,606,281 sequences.
A second calculation counted the same values by inclusion and exclusion over square divisors of \(b\).
I ran the search twice. Both runs found zero hits.
The second run also checked the record by exact fraction comparison.

**checked.cpp** and **checked.txt** give the final search and its output.
**doublecheck.py** and **doublecheck.txt** give the separate count.
**verify.py** and **verify.txt** check the resultant, its transformations and sample contact orders with SymPy.
These checks do not verify the entire proof.
**formula.py** and **formula.txt** implement the construction in section 6.

## 6. A formula at the fourth root

The following construction gives infinitely many distinct triples with \(H<17C^{1/4}\).
It gives no fifth-root guarantee.

Choose an integer \(N\ge6\).
For \(j=0,\ldots,N^2\), place the following point in the unit square.
Braces denote the fractional part.
\[
 \left(\left\{\frac{j}{\sqrt8}\right\},
       \left\{\frac{j}{\sqrt{27}}\right\}\right).
\]
Divide each axis into \(N\) equal half-open intervals.
Two points share a box, since \(N^2+1\) points occupy at most \(N^2\) boxes.
Take the first repeated box. Write \(j>\ell\) for the corresponding indices.
Set
\[
 q=j-\ell,\qquad
 a=\left\lfloor j/\sqrt8\right\rfloor-\left\lfloor\ell/\sqrt8\right\rfloor,\qquad
 b=\left\lfloor j/\sqrt{27}\right\rfloor-\left\lfloor\ell/\sqrt{27}\right\rfloor.
\]
Sort these three integers to get \(A,B,C\).
\[
                     \boxed{q^2,\quad 8a^2,\quad 27b^2}
\]
The shared box gives
\[
 \left|q/\sqrt8-a\right|<1/N,\qquad
 \left|q/\sqrt{27}-b\right|<1/N,\qquad 1/N\le1/\sqrt q.
\]
Thus both \(a,b\) are positive. Each number is powerful.
The three squarefree parts are \(1,2,3\), so the numbers differ.
No fixed \(q>0\) can recur for arbitrarily large \(N\), since \(q/\sqrt8\) is irrational.
Hence \(q\) tends to infinity.

For \(D=8,27\), use \(r=a,b\), respectively.
Expanding the square gives
\[
 |Dr^2-q^2|\le 2\sqrt{Dq}+D/q.
\]
For all sufficiently large \(N\) we have \(q\ge16\). Adding the bounds gives
\[
 H\le 2(\sqrt8+\sqrt{27})\sqrt q+35/q<17\sqrt q\le17C^{1/4}.
\]
This construction uses the elementary box argument for simultaneous approximation.
The program finds the box labels with integer square roots.
For example, the axis with divisor \(\sqrt D\) uses the following integer.
\[
        \left\lfloor\sqrt{\left\lfloor (Nj)^2/D\right\rfloor}\right\rfloor
          =\left\lfloor Nj/\sqrt D\right\rfloor .
\]
Division by \(N\) gives the integer part of \(j/\sqrt D\) and the box index as the remainder.

### Example

At \(N=32\) the program gives \(q=478,\ a=169,\ b=92\).

The sorted triple is \((228484,228488,228528)\). Its width is \(44\).
At \(N=256\) the triple is \((1085966028,1085966116,1085966408)\). Its width is \(380\).
Neither example meets the fifth-root condition.

## 7. A limit for every fixed list of squarefree parts

This argument does not use (2).
Write each integer uniquely as a squarefree positive integer times a square.
For example, \(72=2\cdot6^2\) has squarefree part two.
Fix any finite list of allowed squarefree parts.

**Claim.** For any \(\eta>0\), only finitely many distinct triples from that list satisfy
\[
                        H\le C^{1/4-\eta}.
\]
This holds even without the powerful condition.
Thus the exponent in section 6 is optimal for its fixed list \(1,2,3\).
A smaller constant at that exponent remains possible.

### Proof

Suppose an infinite sequence exists. Pass to fixed squarefree parts \(r,s,t\) and write
\[
                  A=rx^2,\qquad B=sy^2,\qquad C=tz^2.
\]
We have \(A/C\to1\), so all three variables grow proportionally to \(\sqrt C\).
If two squarefree parts agree, the difference between their values grows at least proportionally to \(\sqrt C\).
Indeed, two distinct positive squares with smaller root \(u\) differ by at least \(2u+1\).
Hence \(r,s,t\) are distinct.

Put \(\alpha=\sqrt{r/s}\) and \(\beta=\sqrt{r/t}\).
Distinct squarefree parts make both numbers and their ratio irrational.
The numbers \(1,\alpha,\beta\) are linearly independent over the rationals.
Otherwise \(\beta=a+b\alpha\) for rational \(a,b\).
Squaring forces \(ab=0\). Either choice contradicts irrationality.

Factoring the differences gives
\[
 |x\alpha-y|=\frac{B-A}{s(x\alpha+y)},\qquad
 |x\beta-z|=\frac{C-A}{t(x\beta+z)}.
\]
Both errors are \(O(x^{-1/2-2\eta})\).
Let \(\|u\|\) denote the distance to the nearest integer. Then
\[
 x^{1+2\eta}\|x\alpha\|\|x\beta\|=O(x^{-2\eta})\to0.
\]
[Wolfgang Schmidt, Theorem 1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6041-11511_2006_Article_BF02392078.pdf#page=1)
allows only finitely many positive integers \(x\) with the left side below one.
This contradiction proves the claim.

### What any fifth-root formula would need

For fixed \(M>0\), an infinite family with \(H\le M C^{1/5}\) must use infinitely many different primes with odd exponents across its terms.
A finite set of such primes gives only finitely many squarefree parts.
Apply the claim with \(\eta=1/40\). For \(C\ge M^{40}\), we have \(M C^{1/5}\le C^{9/40}= C^{1/4-\eta}\).
For example, a formula using only squares times one of finitely many fixed multipliers cannot succeed.
