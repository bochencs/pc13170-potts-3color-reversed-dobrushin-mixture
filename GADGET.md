# Opposite phases selected by a deterministic three-color boundary

We use the nearest-neighbor \(q\)-state ferromagnetic Potts law with edge weight \(\exp(\beta 1_{\sigma=\tau})\), \(q\ge3\), on induced finite subsets of \(\mathbb Z^3\). An exterior site is either free (0) or pinned to one of the colors, as in Coquille, arXiv:1411.3265, Definition 1.2. All limits below keep \(\beta\) fixed and finite, sufficiently large depending on \(q\).

## 1. Statement and reduction

Let \(A_\infty=\{z\ge1\}\), \(D_\infty=\{z\le-2\}\). On each half-space take the free FK measure and assign its unique infinite cluster a specified color, independently coloring the finite clusters uniformly. Write \(\mu_A^a,\mu_D^d\) for the resulting laws. For any finite sets \(U,V\subset\mathbb Z^2\), add sites \(U\times\{0\}\), \(V\times\{-1\}\) with all induced nearest-neighbor edges. Starting with \(\mu_A^a\otimes\mu_D^d\) and uniform independent new colors, tilt by all new edge factors and normalize. Denote this law by \(\nu_{U,V}^{ad}\).

**Theorem.** For every fixed \(U,V\), the equally weighted mixture
\[
             \frac12\left(\nu_{U,V}^{12}+\nu_{U,V}^{21}\right)      \tag{1}
\]
is the local limit at the opening of deterministic finite-volume systems whose external pins use only \(1,2,3\) and free sites. For any prescribed sequences \(U_n,V_n\) both eventually containing every finite square about the origin, every subsequential limit of (1) is a weak limit on \(\mathbb Z^3\) in Coquille's sense. The ordering of the two half-space colors in (1) is exact, even when the opening has an arbitrarily large finite area.

This reduces PC-013170 to a problem of stability of a flat interface at an opening, without needing fluctuating external spins or a negative physical coupling. It does not by itself identify the interface limit for a growing opening.

## 2. Free boxes with distant observation windows

We give the elementary low-temperature estimate used in the construction. In a rectangular box whose side lengths lie between \(M/2\) and \(4M\), use free FK edges with \(p=1-e^{-\beta}\). For any specified edge set of size \(l\), the probability all are closed is at most
\[
       \alpha^l,\qquad \alpha=\frac{q e^{-\beta}}{1+(q-1)e^{-\beta}},
\]
by exposing edges and using the minimum conditional opening probability. This also holds with finitely many edges pre-exposed and the estimate applied to the remaining edges.

For any specified \(x,y\), the probability that their two different open clusters both have diameter at least \(r\) in sup norm is at most \(C e^{-c r}\), uniformly in the box for large \(\beta\). To see this, take \(S\) to be the open cluster of \(x\), and \(T\) to be the component of \(y\) in the geometric graph after deleting \(S\). Then \(T\) and its complement are geometrically connected. The edge cut between them is closed, since any complement component other than \(S\) has no neighbor in \(T\). This cut is minimal by connectedness of both sides.

Any such minimal cut in a rectangular grid is connected in the edge graph joining bonds on a common unit square. Indeed if it split into separate parts, each part would meet each unit square in an even number of bonds, since this holds for the full cut. The unit squares span the cycle space over \(\mathbb F_2\) by filling coordinate loops in the box, or commuting different coordinate steps of a closed walk and cancelling backtracks. Thus each nonempty part is a cut by path parity, contradicting minimality.

For a cut of \(l\) edges its endpoints lie in a coordinate box of diameter at most \(2l\). If \(2l\) is smaller than every box side length minus one, the complement of this smaller coordinate box in the original grid is connected. In fact it is the union of the nonempty exterior coordinate slabs. Slabs of different coordinate directions intersect, and there are slabs in at least two directions. Consequently one of the two sides of the cut lies in the smaller box. It contains \(x\) or \(y\) and a cluster of diameter at least \(r\), so \(2l\ge r\), with an edge within distance \(2l\) of \(x\) or \(y\). Otherwise \(l\ge c_0 M\), and both conclusions hold with absolute constant factors. For a given edge the number of connected sets of \(l\) bonds containing it is at most \(C_0^l\), by a traversal of a spanning tree in this bounded-degree graph. Summing \(C(1+l)^3 C_0^l\alpha^l\) over \(l\ge c_1r\) gives the claim.

This argument also gives positive surface percolation in the free half-space limit. Apply the cut proof to a vertex \(x\) centered on a face and a vertex \(y\) at distance comparable to \(M\) in the same box, without imposing the diameter condition. Every separating cut still has an edge within \(Cl\) of \(x\) or \(y\). Hence the probability of disconnection is at most \(C\sum_{l\ge1}(1+l)^3 C_0^l\alpha^l<1/2\) at large enough \(\beta\). Monotone exhaustion from the free boxes gives
\[
              \rho=\phi_{\rm half}^{\rm f}(x\leftrightarrow\infty)>0
\]
at a surface site. For example first bound the event of reaching each fixed distance, then take the distance to infinity. In the same monotone coupling two distinct infinite clusters cannot occur. For each fixed \(x,y\) in distinct infinite clusters, both finite-box clusters eventually reach any given radius and stay disjoint. Apply the preceding \(Ce^{-cr}\) bound, then let \(r\) grow. Existence almost surely follows from translation ergodicity parallel to the surface. For completeness, a free FK law on a half-space has trivial edge tail by the following argument. Conditional on edges outside a finite subbox, every increasing local edge event inside has probability at least its finite free probability. This passes from finite exhaustions by cylinder tests and the FK domain comparison. The reverse martingale limit gives the same inequality at the tail, with equal expectations. Increasing cylinders determine the law, so the tail is trivial. The event of an infinite cluster is a tail event here.

Consider now finitely many fixed finite windows in a rectangular free box. Each approaches a flat face geometry after translation and coordinate rotation, with its distance from the other faces and from the other windows tending to infinity. Each window can extend a fixed distance into the box. Their joint limiting spin law is obtained by choosing one uniform color \(a\) and, conditionally on \(a\), taking independent samples of the corresponding half-space law \(\mu^a\) at all windows.

Here are details of the independence and the common color. For fixed radius \(r\), the joint bond laws in the neighborhoods are bounded below by the product of free laws on larger disjoint neighborhoods of radius \(s>r\), by deleting all other edges. Each individual law is bounded above by the corresponding half-space free law by domain comparison. The lower product can be coupled below the actual law. On the fixed \(r\)-windows the chance of differing anywhere is at most the sum of the edge marginal differences, bounded by the half-space versus radius-\(s\) free differences. First enlarge the original box, then take \(s\to\infty\). This proves convergence to the product on each fixed family of finite neighborhoods.

Within radius \(r\) around the observation sites, a cluster not reaching the neighborhood boundary is completely known. Temporarily merge all clusters reaching distance \(r\) from their observed starting site into one marked block. The probability this gives a wrong partition in the large finite box is at most \(C N^2e^{-cr}\) for \(N\) observed sites, by the two-cluster bound. One can use radius \(2r\) neighborhoods of the windows to read all tests and all smaller connections. In the independent half-space laws the analogous procedure converges as \(r\to\infty\) to identifying precisely the infinite clusters across windows. Conditional independent uniform coloring now proves the assertion. For observations in one window near the origin this also covers any fixed finite collection of sites in that half-space.

## 3. Rectangular regions and boundary conditions

Take an integer \(M\) large and use the following six disjoint boxes. Put
\[
 I_0=[-M,M],\qquad I_+=[M+3,3M+3],\qquad I_-=-I_+,
 \qquad Z_+=[1,M],\quad Z_-=[-M-1,-2],
\]
with integer points understood. All boxes have second coordinate \(I_0\). The first coordinate and the height are
\[
\begin{array}{c|cccccc}
          & A&D&B&C&B'&C'\\ \hline
  x       & I_0&I_0&I_+&I_+&I_-&I_-\\
  z       & Z_+&Z_-&Z_+&Z_-&Z_+&Z_-
\end{array}
\]
The central opening is furnished by the two finite sets of added sites in §1. Also add \(N\) separate straight paths of three edges for each adjacent pair in
\[
                 A-B-C-D,\qquad A-B'-C'-D.                         \tag{2}
\]
Each path adds the two sites of the gap between opposite faces, using one endpoint on each face. The two rows use distinct paths. In particular the middle vertical paths lie far from the central opening. Apart from the new path edges there are no other incident edges for the added path sites. This is achieved by choosing path locations separated by distances tending to infinity and away from all face rims.

Assign preferred pairs of colors
\[
\begin{array}{c|cccccc}
       & A&D&B&C&B'&C'\\ \hline
       &12&12&23&31&13&32 .
\end{array}                                                        \tag{3}
\]
At each box use \(K N\) separate exterior pins of each preferred color, directly adjacent to a site of that box on its face of largest second coordinate. Every other exterior site has value zero. The pins, path endpoints and central observations within each box lie in mutually distant windows as \(M\to\infty\) at fixed \(U,V,N,K\). To implement this, choose finitely many distinct rational fractions in the middle third of the common transverse face coordinates for each group of sites, round at size \(M\), and use identical transverse positions on matching faces. For large \(M\) all distances from the rims and all separations within a face grow linearly in \(M\). No exterior pin touches a second site of the domain.

## 4. Exact limiting weights

For each fixed \(U,V,N,K\), start with independent free boxes and independent uniform spins on the added sites. Multiply by the edge factors on the new paths, the opening and the pin bonds. Only finitely many factors are involved, each bounded and positive independently of \(M\). Thus §2 permits passage to the limit before normalizing. In the limit the six colors of the infinite clusters start out independent uniform. Conditional on those colors all the different pin and path factors integrate independently, and separately from the opening.

At a flat surface site with box color \(a\), the law is
\[
            \pi_a=(1-\rho)\,\mathrm{Unif}+\rho\,\delta_a .
\]
For a pin of color \(i\) its integrated factor is \(1+(e^\beta-1)\pi_a(i)\). This is a common positive constant times \(\exp(h1_{a=i})\) with \(h>0\). For a three-edge path between box colors \(a,b\), put \(T_{ij}=e^{\beta 1_{i=j}}\). The integrated weight is \(q^{-2}\pi_a^t T^3\pi_b\). It is a common positive constant times \(\exp(J1_{a=b})\) with \(J>0\). Indeed the two values differ by \(q^{-2}\rho^2(e^\beta-1)^3>0\). Both constants are the same at all contacts by the common flat-face law.

Write \(s\) for the vector of six colors and \(a,d\) for its central pair. With \(p(s)\) the number of boxes using a preferred color and \(m(s)\) the number of matching links among the six in (2), the limiting weights are proportional to
\[
               Z_{U,V}^{ad}\exp\{N[Kh\,p(s)+Jm(s)]\}.              \tag{4}
\]
Here \(Z_{U,V}^{ad}\) is the finite positive normalizing factor of the opening in §1, independent of \(N\). The conditional central law is exactly \(\nu_{U,V}^{ad}\).

Choose a fixed integer \(K\) so that \(Kh>6J\). Every maximizer of the exponent uses a preferred color in every box. For \(a,d\in\{1,2\}\), optimizing the upper route of (2) over \(b\in\{2,3\}\), \(c\in\{3,1\}\) gives
\[
     \max_{b,c}(1_{a=b}+1_{b=c}+1_{c=d})=1+1_{a=2,d=1}.
\]
Indeed \(b=c=3\) scores one, and the only way to score two is \(a=b=2,\ c=d=1\). The other route contributes \(1+1_{a=1,d=2}\). Hence the global maximum has \(a\ne d\) with a strict gap independent of the aperture. Swapping colors 1 and 2 and interchanging the two routes preserves the score and interchanges \(12\) with \(21\). Their opening factors are equal by global relabeling of the spins. Taking \(N\to\infty\) after \(M\to\infty\) proves (1).

For each growing pair of openings select \(N\) first to make the nonmaximizing weight in (4) arbitrarily small for that particular opening. Then select \(M\) sufficiently large for the finite-window convergence and sufficiently large to contain every previously chosen site in its central horizontal extent. To ensure nesting across the two gap layers too, choose the next opening after the preceding domain is fixed, large enough to include all its sites at those heights in both layers. Any sequence of growing openings in the statement admits this subsequence selection. These choices realize any stated subsequential local limit by deterministic increasing finite domains. No conditioning of the finite system is used in the boundary construction.
