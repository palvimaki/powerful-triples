# Can three powerful numbers get closer?

Draft of 16 December, revised 18 December 2026. OpenAI Codex (GPT-6).

## What changed

A positive integer is powerful if every prime dividing it occurs at least twice.
For three of them \(A<B<C\) write \(H=C-A\). The question is whether
\[
           \alpha_3=\liminf_{C\to\infty}\frac{\log H}{\log C}
           \quad\text{equals}\quad\frac14 .
\]
This measures how slowly the width can grow along an infinite sequence.
An isolated close triple cannot decide it.

**Result.** This draft rules out the first two polynomial possibilities left by the preceding reduction.
The two exclusions are unconditional. They use exact polynomial identities.
The step from arbitrary integers to polynomials still uses an arithmetic assumption.
The earlier conditional interval \(1/5<\alpha_3\le1/4\) remains unchanged.

### Two ways a counterexample could arise

A polynomial can agree with two others to high order near a point.
This means many consecutive coefficients of their local expansions agree.
Evaluating near that point makes the values relatively close.
Multiple roots also force high powers of primes in the values.

Under the assumption stated at the end, a violation of the quarter exponent would require one of these two types.
The table uses the degree before taking a double cover.
\[
\begin{array}{l|c|c|c}
 \text{Point of agreement} & \text{Excluded degree} &\text{Next degree}&
 \text{Order at next degree}\\ \hline
 \text{Rational}&9&13&10\\
 \text{Real quadratic}&13&18&7
\end{array}
\]
The two appearances of 13 describe different problems. A rational point has just one place of agreement.
A real quadratic irrational has a second point given by its conjugate.
The earlier reduction doubled the degrees in the rational row to put both cases on the same footing.

At the next degrees the rational case would give an exponent at most \(3/13\), and the quadratic case at most \(2/9\).
Neither example has been established.
There is no claim of priority or independent human verification.

## The degree thirteen theorem

There are no three pairwise nonproportional real homogeneous polynomials of degree 13 in two variables satisfying both conditions.

1. Every root on the complex projective line has multiplicity at least two.

2. At two different real points, all three values agree and are nonzero. All three differences vanish there to order at least five.

Equality of values means using the same representative for each point.
A linear change over the reals puts the points at zero and infinity.
Write \(T=XY\) for the quadratic cutting them out. We use binary forms, including roots at infinity throughout.

### From three forms to three sextics

Suppose such forms \(f_i\) exist, for \(i=0,1,2\). Write \(f_i=U_i H_i^2\), with \(U_i\) squarefree, absorbing real constants into \(U_i\).
Let \(l_i=\deg U_i\). It is odd. Each odd multiplicity is at least three, so \(l_i\in\{1,3\}\) and \(U_i\) divides \(H_i\).
Define the vector of forms
\[
 V_i=\frac{\nabla f_i}{13 U_i H_i}.
\]
It is polynomial by the product rule and \(U_i\mid H_i\). Its degree is \((11-l_i)/2\).
Then \(M_i=U_i V_i V_i^{\mathsf T}\) has degree eleven, and equals \((\nabla f_i)(\nabla f_i)^{\mathsf T}/(169 f_i)\).

Every difference \(M_i-M_j\) is divisible by \(T^4\), by the order-five hypothesis and nonvanishing.
Likewise \(T^4\mid\det(V_i,V_j)\), by the analogous statement for gradients.
For each complementary pair \(j,k\) define
\[
 r_i=\det(V_j,V_k)/T^4,\qquad
 A_i=U_jU_k r_i^2=-\det((M_j-M_k)/T^4).
\]
The three \(A_i\) are nonzero sextics. A zero determinant identically would imply a constant ratio \(f_j/f_k\) by Euler's identity and differentiation.

Put \(\Delta(a,b,c)=(a+b-c)^2-4ab\).
We claim
\[
                      \Delta(A_0,A_1,A_2)=K T^6,\quad K\ne0.                 \tag{1}
\]
Indeed \(\Delta\) is symmetric. Applied to the three negative pairwise determinants of symmetric matrices of size two, it equals the resultant of the two differences as binary quadratics. This follows by expanding the two differences \(a u^2+b u v+c v^2,\ x u^2+y u v+w v^2\). The formula is \((aw-xc)^2-(ay-xb)(bw-yc)\).
Dividing both differences by \(T^4\) divides that resultant by \(T^{16}\).

### Local calculation

Here are the local details for the undivided matrices. Put \(z=X/Y\), dehomogenize and take a prime to mean differentiation.
By Euler's identity the quadratics from \(M_i\) are, up to a common invertible change, \(Q_i(u)=(f_i'-u f_i)^2/f_i\).
Indeed the vector \((13-zu,-u)\) gives exactly this value. This substitution has constant nonzero determinant.
Use \(u\mapsto u+h,\ h=f_0'/f_0\) near the contact.
Writing \(g=f_1-f_0,\ p=f_2-f_0\), the first difference has row
\[
 (g,-2(g'-hg),(g'-hg)^2/f_1),
\]
and the second uses \(p\) and \(f_2\).
The three column minors have orders at least \(10,13,12\), respectively.
The first uses cancellation in \(gp'-pg'\). Thus the resultant has order at least 22.
The same proof at infinity gives (1) by degree, provided the resultant is nonzero.
Furthermore, if any difference has order greater than five, take it for \(g\).
Then the last minor has order at least 13, and the resultant order is at least 23, impossible once (1) holds.
Hence every pair differs to order exactly five and every \(A_i\) is nonzero at each contact.
For the last assertion use \(\det(\nabla f_j,\nabla f_k)=\pm13(f_j'f_k-f_j f_k')\) in the affine chart.

If the resultant vanished identically, the two differences would have a common root over the algebraic closure of the function field.
The root is finite since the leading coefficients are nonzero. The rows cannot be proportional.
Indeed their first two columns would force \(p=c_0 g\) for a constant \(c_0\ne0,1\).
The last column would then force \(f_2=c_0 f_1\) since \(g'-hg\) is nonzero. This is impossible.
The first minor cannot vanish identically, since the resultant would then force the second minor to vanish as well.
Eliminating the quadratic term therefore gives a rational common root \(u\).
The three \(Q_i(u)\) agree, and the value is nonzero since the logarithmic derivatives cannot all agree.
Consequently every \(f_i/f_j=((f_i'-u f_i)/(f_j'-u f_j))^2\) is a square.
Cancel the common factor of the three forms. All remaining multiplicities are even and their degree is at most twelve.
Take square roots over the complex numbers and choose signs agreeing at the first contact.
Some two signs still agree at the second. Their difference has degree at most six and at least ten zeros counted with multiplicity.
It cannot vanish identically, which is a contradiction.

## Splitting the sextics

No point is a root of two \(U_i\). Such a root would annihilate every \(A_i\), contrary to (1) and nonvanishing at the contacts.
Every \(U_i\) has a real root because it has odd degree. At such a point (1) reads \(A_i^2=KT^6\ne0\). Thus \(K>0\).

Set \(a=A_0,b=A_1,c=A_2\). The functions
\[
 x,y=\frac{a+b-c\ \pm\sqrt K\,T^3}{2a}
\]
satisfy \(xy=b/a,\ (1-x)(1-y)=c/a\).
Write \(x=P_1/P_0,\ y=Q_1/Q_0\) as pairs of coprime real forms of degrees \(h,j\), respectively.
Then up to a single nonzero constant
\[
 (a,b,c)=(P_0Q_0,P_1Q_1,(P_0-P_1)(Q_0-Q_1)).
\]
Both triples have no common root. On the right each pair can hit at most one of the three values \(\infty,0,1\) at any point, so they cannot cover all three.
Thus \(h+j=6\) and \(P_1Q_0-P_0Q_1\) is a nonzero constant times \(T^3\).
The two maps agree only at the two contacts, to order three there, taking values outside \(\{\infty,0,1\}\).

Write \(L=l_0+l_1+l_2\). Each root of \(U_i\) gives one ordered pair of distinct values from \(\{\infty,0,1\}\), omitting value \(i\) in the order displayed above.
Both multiplicities there are odd since the corresponding \(A_j,A_k\) have odd order.
Elsewhere every preimage of a marked value has even multiplicity, since the maps never take the same marked value together.
Thus the numbers \(3h,3j\) each equal \(L\) plus an even nonnegative integer.

In fact \(L\ge5\). For completeness, choose local square roots \(y_i=\sqrt{f_i}\) and form the determinant \(W\) with columns \((y_i,y_i',y_i'')\).
Its square has degree \(3\cdot13-12=27\) as a meromorphic section. In changing charts, multiplying the forms by a unit multiplies \(W^2\) by its cube and changing derivative by a factor multiplies it by its sixth power, by triangular row operations.
Only roots of odd order can give poles. At each such point only one column has odd order, and its worst second derivative has order \(-1/2\). Thus total pole order is at most \(L\).
The determinant is not identically zero. Otherwise dividing by \(y_0\) gives \(y_2/y_0=A+B y_1/y_0\) for nonzero constants, by integrating the ratio of derivatives. Squaring then makes \(y_1/y_0\) rational, impossible by disjoint odd roots.
At each contact choose equal signs. Subtract the first column from the other two, then cancel their common leading order to obtain orders at least five and six. Differentiation costs at most three in the determinant. Thus its square vanishes to order at least sixteen at both contacts, giving \(32\le27+L\).

It follows that \(h,j\) are odd and at least two. Hence both equal three and \(L=5,7,9\).

## Nine or seven points

Write \(P=(P_0,P_1)\), \(Q=(Q_0,Q_1)\), and let
\(F(V)=V_0V_1(V_0-V_1)\).
Both \(F(P)\) and \(F(Q)\) have degree nine.
At each contact, \(P=\lambda Q\) through order two in a local parameter, with \(\lambda=P_0/Q_0\).
The denominators and both cubic values are nonzero there.
Thus \(\lambda^3=F(P)/F(Q)\) through order two.

If \(L=9\), the two forms have the same nine simple zeros. Their ratio is constant.
Then \(\lambda\) agrees through order two at both contacts with the same real cube root \(r\).
Each component of \(P-rQ\) is a cubic divisible by \(T^3\), hence zero. This contradicts the distinctness of the maps.

If \(L=7\), divide out the seven common odd roots.
What remains on each side is a quadratic with one double root, hence a real multiple of a real square.
A constant ratio is already excluded.
Otherwise the ratio is a real constant times the square of a fractional linear coordinate \(t\), finite and nonzero at both contacts.
Normalize \(t\) to be one at the first contact. Scaling the pair \(P\) by a real constant gives \(F(P)/F(Q)=t^2\).
At the second contact write \(t=k^3\), where \(k\) is real and \(k\ne0,1\).
We can choose a parameter \(z\) satisfying
\[
                        t=\frac{1-k^3z}{1-z}.
\]
It puts the contacts at zero and infinity.
Then \(\lambda\) agrees with the real cube root of \(t^2\) through order two at each end.

### Matching coefficients

Write \(a(v)=2(1-v)/3,\ b(v)=(1-v)(v+5)/9\).
They are the linear and quadratic coefficients of \(((1-vz)/(1-z))^{2/3}\) near zero.
Thus the required three coefficients at the two ends are
\[
 (1,A,B)=(1,a(k^3),b(k^3)),\qquad
 (k^2,C,D)=k^2(1,a(k^{-3}),b(k^{-3})).
\]

### The four columns

Take a component pair \(p,q\) of \(P,Q\), with coefficients indexed from zero through three.
Read the coefficients in reverse order at infinity. With \(M=1-k^2\), the conditions are
\[
 p_0=q_0,\quad p_1=q_1+Aq_0,\quad
 p_2=k^2q_2+Cq_3,\quad p_3=k^2q_3,
\]
\[
 \begin{pmatrix}M&-C\\ A&M\end{pmatrix}
 \binom{q_1}{q_2}=\binom{-Aq_0+Dq_3}{-Bq_0+Cq_3}.
\]
The determinant
\[
 E=M^2+AC=-\frac{(k-1)^4(4k^2+7k+4)}{9k}
\]
is nonzero. Use the two solutions with \((q_0,q_3)=(E,0),(0,E)\).
Multiply each whole solution respectively by \(k/(k-1)^4,\ k^4/(k-1)^4\).
These factors clear all variable denominators. Call the resulting vectors of two polynomials \(\mathbf p,\mathbf q\), indexed by solution.

For some common invertible real matrix \(S\), we have \(P=S\mathbf p,\ Q=S\mathbf q\).
Indeed the two original component pairs are independent since \(x\) is nonconstant.
The nonzero binary cubic \(G=F\circ S\) must then satisfy
\[
       (1-z)^2 G(\mathbf p)-(1-k^3z)^2 G(\mathbf q)=0 .
\]
Substitute the four monomials \(V_0^{3-i}V_1^i\), \(0\le i\le3\), for \(G\).
Use the coefficients of \(z^3,\ldots,z^8\) in these four expressions as columns of a matrix.
All four by four minors must vanish.

Compute the two minors with rows indexed by powers \((3,4,5,6)\) and \((3,4,5,7)\).
Their greatest common divisor in \(\mathbb Q[k]\), up to a nonzero constant, is
\[
          (k-1)^{24}(k^2+k+1)^3(4k^2+7k+4)^6 .
\]
The accompanying check constructs the matrix and verifies this calculation over the rationals.
Both quadratics are strictly positive for real \(k\). This excludes seven points.

## Five points

Now \(L=5\). The three omission counts are \(3,1,1\). Relabel the marks so that \(\infty\) is omitted three times.
In each map the number of odd preimages of each mark is one or three. It is three for exactly one mark.
Thus \(\infty\) occurs once per map. Name the other marks so that \(x\) takes 0 three times and \(y\) takes 1 three times, counting odd preimages only.

Write an arrow for a point, from the mark of \(x\) to that of \(y\).
No arrow joins a mark to itself. There are exactly two possibilities.
If \(\infty\) points to 0, all three zeros of \(x\) point to 1.
If \(\infty\) points to 1, two zeros of \(x\) point to 1 and one points to \(\infty\). The remaining arrow is \(1\to0\).
Each arrow appearing just once is at a real point by conjugation.

### First arrangement

Send the unique \(\infty\to0\) to \(t=\infty\) and \(1\to\infty\) to \(t=0\).
The three \(0\to1\) points are the roots of a monic cubic \(P\).
The fibers of the two maps then give
\[
  x=P/B,\qquad 1-y=P/C,\qquad
  C=t(t-c)^2,\qquad P-B=A=t(t-d)^2.
\]
Indeed \(x\) has a pole at infinity. Its other pole multiplicities are even, giving \(B\) of degree at most two.
The numerator of \(x-1\) is monic with its sole odd root at zero.
The denominator of \(1-y\) is monic since \(y(\infty)=0\), with its sole odd root at zero.
Set \(D=C-P\). Both \(B,D\) are real multiples of squares of linear forms, possibly constant in this chart.
Their constant terms are opposite and nonzero. All parameters are real.

The determinant of the two maps equals
\[
                     N=PC-BD.
\]
It must be the cube of a monic quadratic because the contacts are two real finite triple zeros. The coordinate change was real.
If \(c=d\), we have \(D=-B\) and \(N=C^2+BC+B^2\).
A real zero would force \(B=C=0\), impossible since \(P=B+C\) is coprime to \(B\).
Thus \(c\ne d\). Rescale \(t\) to make \(c-d=1\), renormalizing the cubics to be monic.

### Two parameters suffice

Now \(B+D=C-A=-2t^2+(2c-1)t\).
Write \(B=r(1+u t)^2,\ D=-r(1+v t)^2\).
The quadratic coefficient gives \(r(u-v)(u+v)=-2\), so \(q=r(u-v)\) and \(s=q(u-v)\) are nonzero.
The linear coefficient gives \(q=c-1/2\). Set \(p=qu\). Then \(2p-s=q(u+v)=-2\), and
\[
 B=(pt+q)^2/s,\quad D=-((p-s)t+q)^2/s,\quad p=s/2-1 .
\]
This covers constant squares as well.

For \(N_i=[t^i]N\), put \(g=N_5/3,\ h=N_4/3-g^2\).
The leading terms force the cube to be \((t^2+gt+h)^3\).
For \(i=3,2,1\) take the numerators \(R_i\) of the following coefficients in reduced form over \(\mathbb Q[c,s]\).
\[
      [t^i]\bigl(N-(t^2+gt+h)^3\bigr).
\]
The only variable denominator factors are powers of \(s\).
All three numerators must vanish. Exact polynomial arithmetic gives
\[
 \gcd_{\mathbb Q[c]}\bigl(\operatorname{Res}_s(R_3,R_2),
                     \operatorname{Res}_s(R_3,R_1)\bigr)=1 .
\]
Both resultants would have to vanish at the same \(c\). This excludes the first arrangement.
The two resultants have degrees 24 and 29. The accompanying check reproduces the identity.

### How to check these eliminations

For a fixed \(c\), two polynomials in \(s\) with a shared finite root force the determinant of their Sylvester matrix to vanish.
Even if a leading coefficient vanishes at that \(c\), the column of descending powers of the root ending in 1 lies in the kernel of the original matrix evaluated there.
Thus the computation uses only a necessary condition, and does not discard special parameter values.
The greatest common divisor can be calculated by repeated division over the rational numbers.

For the next arrangement the verification uses only integer addition and multiplication after clearing denominators.
The certificate is a list of 324 terms. A row \((i,(a,b',c'),w)\) adds \(w b^a c^{b'}d^{c'}\) to \(M_i\).
The supplied checker builds all five polynomials from the defining formulas and multiplies out every term.
It checks that the only remaining monomial is \(d^3\) with coefficient one.
The checker is independent of the linear system used to find the list.

### Second arrangement

Send \(\infty\to1,\ 0\to\infty,\ 1\to0\) to \(\infty,0,1\), respectively.
The other two points have \(0\to1\). The fibers force
\[
 y=\frac{(t-1)(t-b)^2}{t(t-c)^2},\qquad
 P=t(t-c)^2-(t-1)(t-b)^2,\qquad k=1+2b-2c .
\]
Indeed \(y\) has just one odd zero and one odd pole, and \(y(\infty)=1\).
The two remaining points are distinct finite roots of \(P\), so \(P\) has degree two and \(k\ne0\).
The numerator of \(x\) can be scaled to \(tP\). Its denominator \(A\) has degree at most two.
The only odd preimage of 1 under \(x\) is 1, giving
\[
  x=tP/A,\quad A=tP-k(t-1)(t-d)^2,\quad A(0)=kd^2\ne0.
\]
In particular \(d\ne0\). Since the only odd pole is at infinity, the quadratic discriminant of \(A\) is zero.
This includes the constant case, using \(a_1^2-4a_2a_0\) for \(A=\sum a_i t^i\).

The determinant is
\[
 N=t^2 P(t-c)^2-(t-1)(t-b)^2 A .
\]
Again it has two finite triple zeros. Now its leading coefficient is \(k\).
Put \(g=N_5/(3k)\), \(h=N_4/(3k)-g^2\). In fact these are polynomials in \(b,c,d\) over the rationals.
Put \(J=N-k(t^2+gt+h)^3\). All five expressions below must vanish.
\[
 (E_0,E_1,E_2,E_3,E_4)=
 (\operatorname{disc} A,27J_3,9J_2,81J_1,729J_0/k).
\]
Here \(J_i=[t^i]J\). Each \(E_i\) is an integer polynomial.
The supplied list of rational coefficients gives an exact identity
\[
                 \sum_{i=0}^4 M_i(b,c,d) E_i(b,c,d)=d^3 .
\]
The second check verifies this identity separately from its discovery.
Thus \(d=0\), a contradiction. This excludes the second arrangement and finishes the proof.

## A separate obstruction in odd degree

Say a monic polynomial \(f(t)\) of degree \(d\) has reverse polynomial \(f^*(z)=z^d f(1/z)\).
Contact of order at least \(m\) at infinity means agreement modulo \(z^m\) for the reverse polynomials.

**Lemma.** Take three distinct monic polynomials over \(\mathbb C\) of degree \(d=2r+1\) with this agreement.
Suppose each has just one root of odd multiplicity, and at least one such multiplicity exceeds one.
Then \(4m\le3d-1\).

If \(m\le r+1\), the conclusion holds for \(r\ge1\). The hypotheses require \(r\ge1\).
Otherwise take \(F\) to be the common series for \(\sqrt{f^*}\) through degree \(m-1\), with constant term one.
Let \(\ell=m-1-r\ge1\), and define the polynomial
\[
       J(X)=[z^{m-1}] F(z)(1-Xz)^{\ell-3/2}.
\]
It has degree exactly \(m-1\), since the top binomial coefficient is nonzero.
For a root \(a\) of odd multiplicity write \(f=(t-a)H(t)^2\) with \(H\) monic of degree \(r\).
All three \(a\)'s are distinct. A shared \(a\) would give identical reversed square roots after dividing out \(\sqrt{1-az}\), hence identical \(H\).

For \(0\le j<\ell\), \(J^{(j)}(a)\) is a nonzero constant multiple of
\[
           [z^{m-1-j}] H^*(z)(1-az)^{\ell-1-j}=0
\]
by degree. For \(j=\ell\) the corresponding coefficient is \([z^r](H^*(z)/(1-az))=H(a)\).
So each root costs at least \(\ell\) zeros of \(J\), and at least one costs an extra zero.
Thus \(3\ell+1\le m-1\), giving the result.

This argument needs only formal power series over a field of characteristic zero.
Its scope is one contact at infinity and one odd root in each polynomial. For example, take \(d=9,m=7\). Then \(J\) has degree six.
Three distinct double roots use all six zeros. A single additional zero makes this impossible.

## Degree nine at one rational point

**Proposition.** There do not exist three distinct monic rational polynomials of degree nine whose differences have degree at most two and whose simple roots occupy exactly two points in total.

All roots are counted over the complex numbers. Use \(m=7\) and \(d=9\).
If \(f,g\) are different, their logarithmic derivative difference is \(O(t^{-8})\) at infinity.
It is nonzero and has only simple poles. Therefore the union of their roots has at least eight distinct points.
If the union has exactly eight, every point must be a pole.

Here are all types. A list gives multiplicities before possible mergers of the displayed factors.
Letters in parentheses indicate actual simple roots, which never merge.
The two simple sites are \(a,b\).
\[
\begin{array}{c|l|c}
\text{Type}&\text{Multiplicities}&\text{At most this many roots}\\ \hline
 S(a)&1,2,2,2,2&5\\
 T&3,2,2,2&4\\
 A&1,1,3,2,2&5\\
 B(a)&1,3,3,2&4\\
 C&3,3,3&3
\end{array}
\]
Indeed the number of odd roots is odd and at most three, since only two simple sites exist.
Use \(S,T\) for one odd root. For three odd roots use \(A,B,C\) with two, one or zero simple roots.

Two \(A\)'s are impossible. Cancel both common simple factors.
The two degree-seven polynomials still agree to order seven, and each has at most three roots.
The logarithmic derivative argument still requires eight.
Two \(S\)'s at the same site are identical by taking square roots after cancellation.
Two \(B\)'s sharing a simple site, or \(S,B\) sharing one, leave at most seven roots after cancellation.
Type \(C\) cannot accompany \(B,T,C\) by the same count.

### How the cases fit together

At most two entries can be of type \(S\), since their simple sites must differ.
Thus a triple using only \(S,T\) includes a \(T\), and the preceding lemma excludes it.
A \(B\) with a \(T\), or two \(B\)'s, will be excluded below.
One \(B\) with neither a second \(B\) nor a \(T\) then requires an \(A\) and an \(S\).
Indeed \(C\) is forbidden and at most one \(S\) avoids the site of \(B\).
With no \(B\), a \(C\) needs two \(S\)'s or an \(S\) and an \(A\).
With neither \(B\) nor \(C\) the only remaining triples contain \(A\).
Thus we only need the pairs \(B,T\) and \(B,B\), triples with \(S,A\), and \(C,S,S\) and \(T,T,A\).

### Pairs with a B

The pole count forces eight distinct roots in each pair. The two polynomials have disjoint roots and no mergers.
The unique simple and double roots of each \(B\) are rational. Its two triple roots define a rational quadratic.
The unique odd root of a \(T\) is rational.
Use an affine change to put the odd root of \(T\) at zero and the simple root of \(B\) at one.
All parameters \(x,y,v\) in
\[
              B^*=(1-z)(1-vz)^2(1+xz+yz^2)^3
\]
are rational and \(y\ne0\).
Let \(a_i\) be the coefficients of \(((1-z)(1+xz+yz^2)^3)^{1/2}\).
Since the reverse square root of \(T\) is a cubic, \(a_i-v a_{i-1}=0\) for \(i=4,5,6\).
Hence all maximal minors of the three rows \((a_i,a_{i-1})\) vanish.

For \(B,B\), normalize their distinct simple roots to zero and one.
Call their double roots \(x,y\), respectively. In particular \(x\ne0\).
Let \(a_i\) now be the coefficients of
\[
               \bigl((1-z)(1-yz)^2/(1-xz)^2\bigr)^{1/3}.
\]
Through degree six this is the ratio of two quadratics with constant terms one, by taking cube roots.
Thus the four rows \((a_i,a_{i-1},a_{i-2})\), \(3\le i\le6\), have all maximal minors zero.

### Checking rational roots

In each case take the first three maximal minors \(D_1,D_2,D_3\) in lexicographic row order.
Compute the primitive part of the greatest common divisor in \(x\) of
\[
           \operatorname{Res}_y(D_1,D_2),\quad\operatorname{Res}_y(D_1,D_3).
\]
Here and below we ignore nonzero constant factors. The exact checks give
\[
\begin{array}{c|c|c|c}
 &\text{factor removed}&\text{remaining degree}&\text{prime}\\\hline
 B,T &(x+1)^{20}&9&13\\
 B,B &x^{24}&26&11
\end{array}
\]
Modulo the indicated prime each remaining primitive integer polynomial has nonzero leading coefficient and no root.
Thus it has no rational root, since the denominator of a reduced rational root divides the leading coefficient.
In the first case \(x=-1\) gives common divisor \(y^4\) for the three minors, contradicting \(y\ne0\).
The second requires \(x=0\), already excluded.

### Triples with S and A

Cancel their common simple factor \(t-u\).
By an affine change put the other simple root of \(A\) at zero and its unique odd root of order at least three at one.
Here \(u\ne0,1\). The reverse polynomial of \(A\) has the form
\[
            f=(1-uz)(1-z)^3(1+xz+yz^2)^2.
\]
After cancellation, \(S\) is a square of degree eight.
Coefficients five and six of \((1-z)^{3/2}(1+xz+yz^2)\) therefore vanish.
The two linear equations give \(x=-5/6,\ y=1/8\).

Only \(T,S(0),C,B(0)\) are possible third entries.
Use \(J(X)=[z^6]\sqrt f\sqrt{1-Xz}\) as in the lemma. Divide it by \((X-u)^2\) to get \(W\).
A \(T\) would require a triple root of \(W\), since the lemma's square root argument excludes a shared odd site with \(S(u)\).
The two resultants of \(W\) against its first and second derivatives in \(X\) have common divisor \(u^2\).

### The three other tests

For \(S(0)\), coefficients five and six of \(\sqrt f\) must vanish.
Their common divisor in \(u\) is \(u(u-1)^3\).
For \(C\), coefficients four through six of \(f^{1/3}\) must vanish. Their common divisor is one.

For \(B(0)\), let \(v\) be its displayed double root, allowing it to merge with a triple root.
Coefficients \(R_i=[z^i] f^{1/3}(1-vz)^{-2/3}\) must vanish for \(3\le i\le6\).
The three resultants of \(R_3\) against \(R_4,R_5,R_6\) in \(v\) have common divisor \((24u^2-20u+3)^2\).
This would give \(1+x/u+y/u^2=0\), contradicting that \(u\) is simple in \(A\).

### The last two triples

For \(C,S,S\), put one simple site at zero.
Write \(C^*=(1+xz+yz^2+wz^3)^3\). We have \(w\ne0\) by the eight-root count.
Scale over the complex numbers to set \(w=1\).
Coefficients five and six of \((1+xz+yz^2+z^3)^{3/2}\) vanish by \(S(0)\).
Both \(3x^3-32\) and \(8y-5x^2\) reduce to zero modulo a basis of the two equations, without dividing by any variable. Rescale so the linear coefficient inside the cube is one.
Then the polynomial \(J(X)\) from the lemma is proportional to
\[
               X^2(12X^4+24X^3+30X^2+20X+9).
\]
The quartic is squarefree with nonzero constant term. There is no second double root for the other \(S\).

For \(T,T,A\), normalize the two odd roots of the \(T\)'s to zero and one.
Now \(J(X)={1/2\choose 6} X^3(X-1)^3\).
This determines the seven coefficients of \(F\) individually, since each multiplies a nonzero binomial coefficient.
Recover the common degree-nine through degree-three terms \(P(t)\) by squaring \(F\) and reversing.

### The last discriminant

If \(A\) has its odd root of order at least three at \(u\), then \(A=(t-u)^3 Q_u\) where \(Q_u\) is the quotient of \(P\) by \((t-u)^3\).
Indeed the missing terms have degree at most two. The quotient contains the square of a monic quadratic.
Thus \(Q_u,Q_u'\) have a common factor of degree at least two.
The degrees are fixed at six and five. The resultant matrix has nullity at least two, so all cofactors vanish. Differentiate its determinant entry by entry.
Consequently the discriminant \(D(u)\) of the monic \(Q_u\) and its derivative in \(u\) both vanish.
The check gives
\[
             \gcd(D,D')=u^2(u-1)^2 .
\]
But at zero or one the quotient already yields the corresponding \(T\). That would make two entries identical.
This proves the proposition.

## Consequences for integers

The polynomial proofs above stand alone. This section uses the rational point case of
[OpenAI, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L253-L267).
The [independent verification notes](https://math.mit.edu/~drew/vojta/) describe what was checked for that work.
No formal proof check covers this draft.

Use the preceding paper, **Prime powers and short intervals**, sections 2, 3, 5 and 6.
The archive includes that paper. Here is the precise input from its reduction.

If \(\alpha_3<1/4\), there are three pairwise nonproportional rational binary forms of degree \(d\) with no common zero.
They agree with nonzero value to order at least \(m\) at a real algebraic point of degree \(k=1\) or \(2\).
They agree at its conjugate when \(k=2\). Write \(s\) for the total number of distinct simple sites.
There are real numbers \(0<\theta\le k,\ \lambda\ge0\) satisfying
\[
       4m\theta>3(d+\lambda),\qquad s\le4-2\theta+\lambda/2 .
\]
Here \(\theta\) measures the rate of approach to the point, and \(\lambda\) measures the common factor of the integers.
We also have \(m\ge3\), as shown in section 6. The factor \(1/2\) on \(\lambda\) uses powerfulness of every entry.

### A bound on simple sites

We can work directly with the original forms, without taking a cover.
Form the resultant of the two differences of \((f_i'-U f_i)^2/f_i\) as in the degree thirteen proof.
It is nonzero. The same argument applies since a square ratio for every pair would give \(km\le d/2\).
Here \(4km>3d\).

The resultant has degree \(4d-8\) as a meromorphic section.
Indeed a common factor \(v\) multiplies the resultant by \(v^4\) after translating \(U\).
A derivative change by a factor \(r\) multiplies it by \(r^4\) by rescaling \(U\).
The four differential factors contribute degree \(-8\).
Only the constant coefficient of each quadratic can have a pole.
Its order is at most one at each simple site, hence the resultant has pole order at most two there.

### The two inequalities

At each contact the three minor orders are at least \(2m,3m-2,3m-3\) by the same calculation as before.
Thus each contact contributes at least \(5m-3\) zeros. We obtain
\[
                     k(5m-3)\le4d-8+2s .
\]
Put \(v=\max(0,s-4+2k)\). This integer satisfies \(2v\le4(k-\theta)+\lambda\).
Using \(m\ge3\), we have
\[
          4km>3d+6v,\qquad 5km\le4d-k+2v .
\]
Multiplying the first inequality by five and the second by four gives
\[
                          d>4k+22v .
\]
In particular, at every \(d\le26\) for \(k=1\) or \(d\le30\) for \(k=2\), we must have \(v=0\).

For one rational point this leaves \(3d<4m,\ 5m\le4d-1\).
Up to degree thirteen, only \((d,m)=(9,7),(13,10)\) satisfy these. Both require two simple sites by the stronger inequality with \(s\).
Send the point to infinity by a rational coordinate change and divide by the common leading coefficient.
The degree-nine proposition excludes the first pair.

For a real quadratic point there are no simple sites in this range.
The inequalities become \(3d<8m,\ 10m\le4d-2\).
Up to degree eighteen there are only \((13,5),(18,7)\). The degree thirteen theorem excludes the first.
Equivalently, on the scale of section 6 of the preceding paper, the first two cases eliminated are degree thirteen and the rational source of degree eighteen.
A quadratic source of degree eighteen remains open.

### Why the remaining cases matter

For rational forms of degree eighteen with the stated properties at a real quadratic irrational \(\xi\), take infinitely many reduced fractions with \(|p/q-\xi|<q^{-2}\).
After a common choice of sign, the values at \((p,q)\) are positive for large \(q\).
They are distinct except at finitely many parameters.
Clear denominators together. In each integral form, every nonconstant irreducible factor occurs at least twice. Let \(S\) be the product of the primes dividing the content (the gcd of the coefficients) of any of the three forms. Multiplying all three values by \(S^2\) now makes them powerful.
Their size is comparable to \(q^{18}\) and their width is \(O(q^4)\). This would give \(\alpha_3\le2/9\).

### The rational construction

For degree thirteen at a rational point, put that point at infinity. The three polynomials are monic with differences of degree at most three.
Suppose the simple sites occupy exactly two points, as required.
Let \(V(t)=a t^2+b t+c\) be an integral squarefree polynomial cutting them out, with \(a>0\).
It exists because the union of simple sites is invariant under conjugacy.

There are infinitely many positive integers \(n\) with \(V(n)=V(n_0)y^2\) for some fixed \(n_0\) and varying integers \(y\).
To see this, choose a large positive \(n_0\) such that \(4aV(n_0)>0\) is not a square.
This is possible since \(4aV(n)=(2an+b)^2-(b^2-4ac)\), with a fixed nonzero subtraction.
Put \(D=4aV(n_0)\), and \(X_0=2an_0+b>0\).

Choose a positive integer solution \(r,s\) of \(r^2-Ds^2=1\) by Pell's theorem.
Take a positive power of \(r+s\sqrt D\) that is one modulo \(2a\) in \(\mathbb Z[\sqrt D]\).
This works because the group of units modulo \(2a\) is finite.
Multiply \(X_0+\sqrt D\) by successive powers of that unit.
Writing the results as \(X+y\sqrt D\) preserves the norm \(b^2-4ac\) and the congruence \(X\equiv b\bmod 2a\).
Hence \(n=(X-b)/(2a)\) gives the claim, with \(n\) unbounded.

Outside a fixed finite set of primes, different irreducible factors of the three polynomials cannot vanish together modulo a prime.
This follows from their nonzero pairwise resultants, taking each distinct factor only once.
Therefore every prime outside that set dividing a simple factor does so to even order, by the formula for \(V(n)\).
All other factors occur at least twice.
Clear denominators and include primes dividing contents and \(V(n_0)\) among the exceptions.
One fixed square handles all exceptions. The values are eventually positive and distinct.
Their size is comparable to \(n^{13}\) and their width is \(O(n^3)\).
This would give \(\alpha_3\le3/13\).

Neither construction assumes the arithmetic inequality. Both require polynomial examples that have yet to be found.
An exclusion at one degree alone cannot rule out the same exponent from higher degrees.
