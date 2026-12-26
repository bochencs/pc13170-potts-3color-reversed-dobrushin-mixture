# Arbitrary weights for all horizontal orientations and pure colors

For \(a\ne d\), let \(P^{ad}\) denote the horizontal Dobrushin state with color \(a\) above and \(d\) below the same fixed plane. Put \(P^{aa}=P^a\), the ordinary pure state of color \(a\). At the same sufficiently low temperatures and \(q\ge3\), every law
\[
               \sum_{a,d=1}^q \lambda_{ad}P^{ad},
       \qquad \lambda_{ad}\ge0,\quad \sum_{a,d}\lambda_{ad}=1          \tag{1}
\]
is a weak limit with deterministic boundary conditions. All components use the same horizontal plane location. This strengthens the equal reversed-pair construction in [GADGET](GADGET.md). The latter does not require this extension.

## 1. Arbitrary finite rewards

Keep the two central boxes \(A,D\) from GADGET with any fixed finite opening \(U,V\). As in that proof let \(\rho>0\) be the infinite-cluster probability at the face of the free half-space and put
\[
                     r=\frac{e^\beta-1}{e^\beta+q-1}\in(0,1).
\]
A straight path of \(l\) bonds from a box to a deterministic exterior pin of color \(i\), with \(l-1\) intervening sites, gives, up to a common factor, a reward in the log weight of
\[
     h_l\,1_{s=i},\qquad
     h_l=\log\frac{1+(q-1)\rho r^l}{1-\rho r^l},
\]
when the box color is \(s\). A straight path of \(l\) bonds between two boxes with colors \(s,t\) gives
\[
      J_l\,1_{s=t},\qquad
      J_l=\log\frac{1+(q-1)\rho^2 r^l}{1-\rho^2 r^l}.
\]
These follow by the two eigenvalues of the color transfer matrix in GADGET §4 and the independent limiting endpoint laws. Both increments are positive and tend to zero. Thus by taking \(l\) large and rounding contact counts, one can approximate any finite nonnegative reward to any absolute accuracy. A single-box function may also have negative entries, since we can first add a common constant. The spatial size limit is always taken at fixed counts and lengths.

## 2. Producing a single two-color entry

Use an auxiliary pair of boxes \(B_{ij},C_{ij}\) for each ordered pair \(i,j\). Choose \(k=k(i,j)\) different from both \(i\) and \(j\), also when \(i=j\). Connect \(A\) to \(B_{ij}\) and \(D\) to \(C_{ij}\) with \(N\) paths each of length three, for reward \(L=NJ_3\) on each equality. Keep \(N\) the same for all these connections.

Use single-box rewards \(2L\) at \(i\) and \(5L/2\) at \(k\) for \(B_{ij}\), zero at all other colors. Use \(j,k\) correspondingly for \(C_{ij}\). For fixed \(a,d\), independently maximizing these terms and the strong equality terms forces
\[
 b_{ij}=\begin{cases}i&a=i,\\ k&a\ne i,\end{cases}
 \qquad
 c_{ij}=\begin{cases}j&d=j,\\ k&d\ne j.\end{cases}                  \tag{2}
\]
The gap at each box is at least \(L/2\). Indeed when \(a=i\), color \(i\) gives \(3L\) and color \(k\) gives \(5L/2\). When \(a=k\), color \(k\) gives \(7L/2\). Otherwise \(k\) gives \(5L/2\) against at most \(2L\). The second test is identical. The scores at (2) of all terms used so far sum to a function of \(a\) plus a function of \(d\).

Connect \(B_{ij}\) to \(C_{ij}\) by paths giving a further reward \(t_{ij}\ge0\) for equality. Write \(X=1_{a=i}\), \(Y=1_{d=j}\). At (2) this contributes
\[
        t_{ij}\big(1-X-Y+(1+1_{i=j})XY\big).                        \tag{3}
\]
In particular the coefficient of \(XY\) is positive for **every** ordered pair, including different colors.

For any real matrix \(W=(W_{ad})\), use
\[
             t_{ij}=\frac{W_{ij}-\min_{a,d}W_{ad}}{1+1_{i=j}}.
\]
Keep these finite numbers fixed while increasing \(L\). Correct the single-coordinate terms in (3) and the scores at (2) by adding the negative of their sum as two single-box functions on \(A,D\). The value at (2) now equals \(W_{ad}\) up to a common constant. Every deviation from (2) loses at least \(L/2-\sum_{i,j}t_{ij}\), before errors from rounding. For each \(N\) choose all lengths and counts of the weak connections and pin paths so the sum of absolute log-weight errors is at most \(1/N\) uniformly in the assignments. This is possible by §1, even for the compensating terms of size \(O(L)\). At fixed \(q\) the number of assignments is bounded independently of \(N\). Thus after the box limit and then \(N\to\infty\), summing over the auxiliaries gives precisely the relative weights \(\exp(W_{ad})\).

## 3. Geometry of the contacts

The pairs all lie on the positive first-coordinate side of \(A,D\) and occupy mutually separated strips in the second coordinate. For example, use a small positive constant \(c<1/(20q^2)\). Inside the middle half of \([-M,M]\) place \(q^2\) intervals of length \(\lfloor cM\rfloor\) with gaps at least \(\lfloor cM\rfloor\). Give the two boxes of a pair the same interval, and the same first-coordinate interval starting at \(M+3\) of that length. Put the lower face of \(B_{ij}\) at \(z=1\) and the upper face of \(C_{ij}\) at \(z=1-l\), where \(l\ge 3\) is the chosen length for (3). Make each box \(\lfloor cM\rfloor\) sites tall. All other directions are as in GADGET. The central and auxiliary boxes have bounded aspect ratios and diverging side lengths.

The strong paths use the two-site gap in the first coordinate, at heights in the interior of the overlap of the respective vertical ranges. The paths for (3) are vertical through the gap in their strip. Pin paths for all boxes may extend from the face at largest second coordinate. For fixed counts and lengths, as \(M\to\infty\) these paths fit well inside the available free space. In all cases choose separate locations by distinct fixed transverse fractions and stay a positive fraction of the side length away from every rim. Unused exterior sites have value zero. No path has unintended nearest-neighbor contacts. The surface-window estimates of GADGET §2 apply to each of these boxes, with its own side length as size parameter. Hence the independent limiting weights used above hold simultaneously.

## 4. The aperture law and the final limit

For a positive matrix of probabilities \(\lambda\), take \(W_{ad}=\log\lambda_{ad}-\log Z^{ad}_{U,V}\) where \(Z^{ad}_{U,V}\) is the finite positive opening normalization in GADGET §4. Thus the local law after the preceding limits is exactly
\[
                        \sum_{a,d}\lambda_{ad}\nu^{ad}_{U,V}.
\]
Approximate matrices with zero entries by strictly positive probability matrices. The resulting error is at most the total variation distance on the finite pair space, independent of the size of the opening.

Grow the openings as in [RIM](RIM.md) §1. For \(a\ne d\), [MATCH](MATCH.md) gives \(\nu^{ad}_{U_n,V_n}\to P^{ad}\) by permutation of colors. For \(a=d\), start with the same perforated cylinder under one common exterior color \(a\). Its fixed-opening horizontal exhaustion gives \(\nu^{aa}_{U_n,V_n}\) exactly as in MATCH §2. In any cube of radius \(n/2\) about the origin its FK bonds have the ordinary law with a random outer wiring. Local comparison with the fully wired pure-color law by MATCH §1 gives convergence of every fixed edge window.

For a fixed upper-half site in the intact upper half-cylinder \(z\ge1\), the FK law there dominates the law before adding the opening. Therefore its probability of reaching the fixed wired side is at least the half-cylinder probability. To identify long connections uniformly, choose a large finite collection of sites in the upper half-space at fixed locations. With probability arbitrarily close to one at least one reaches the wired side in the intact half-cylinder, by the free half-space limit of MATCH §1 and existence of its infinite cluster. Take for example all vertices of a growing finite upper-half box. This lower bound persists after adding the opening.

Fix the finite collection and a test site. In a large but fixed intact cube around them, any two disjoint paths of open clusters from these sites reaching distance \(r\) without being joined inside the radius-\(2r\) cube are tested by a finite event. As \(n\to\infty\) its probability converges to that in ordinary full-space FK, which tends to zero as \(r\to\infty\) by uniqueness of the infinite cluster. This uniqueness follows from GADGET §2 with full boxes, and equality of local free and wired bond laws follows from MATCH §1. The selected site that reaches the wired side necessarily exits every fixed cube as \(m\to\infty\). A union bound over the finite collection now shows that a test site reaching radius \(r\) connects to the wired side except with vanishing probability, taking \(m\to\infty\), then \(n\to\infty\), then \(r\to\infty\), and finally increasing the collection. Short clusters retain independent uniform colors. This proves the pure-color claim.

Choose the diagonal sequence of increasing finite domains as in GADGET §4. Each new opening may cover all the previous sites in the two gap levels, and the two next central boxes may then contain all remaining previous sites. Choosing accuracies tending to zero on growing windows proves (1).
