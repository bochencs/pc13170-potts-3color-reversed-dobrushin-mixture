# Direct derivation of the interface comparison

This gives a separate proof of [RIM](RIM.md) §4, equation (3). It needs only the elementary local comparison in [MATCH](MATCH.md) §1 and the geometric hypotheses there in RIM §4. In particular, no expansion theorem for the interface weight is required.

## 1. A finite-volume identity

First truncate the cylinder above and below, far beyond the two specified interfaces. Work on the full lattice with every exterior bond fixed, including the exterior seam of the two-color Dobrushin boundary. The random bond set \(R\) consists of bonds with at least one endpoint inside the truncation. In formulas, identify a bond and its dual face. Put
\[
 p=1-e^{-\beta},\quad I=\mathcal I\cap R,\quad
 A(\mathcal I)=(\mathcal I\cup\partial\mathcal I)\cap R.
\]
The full interface \(\mathcal I\) includes the fixed seam, and \(\partial\mathcal I\) uses edge adjacency of plaquettes. For a specified possible interface, the closed random bonds are precisely \(I\cup X\) for arbitrary \(X\subset R\setminus A(\mathcal I)\). Indeed the interface itself separates the two exterior sides, and its immediate non-interface neighbors must stay open. Conversely these conditions ensure exactly this interface.

Write \(\kappa(S)\) for the number of components when the closed bonds of the **full lattice** are just \(S\). Thus for \(S=X\) every exterior bond, including the seam, is open. Then
\[
              \kappa(\mathcal I\cup X)-1
                 =(\kappa(\mathcal I)-1)+(\kappa(X)-1).             \tag{1}
\]
Over \(\mathbb F_2\), a gradient supported on \(S\) is specified by its values on bonds of \(S\), subject to vanishing of the sum around each elementary square. These conditions suffice by finite path integration. The dimension is \(\kappa(S)-1\), also when the fixed exterior seam is present, since component labels are arbitrary modulo a common constant. No elementary square contains bonds of both \(\mathcal I\) and \(X\). Such bonds would have dual faces sharing an edge. Hence the equations split as a direct sum, proving (1).

Let \(\phi_{\rm w}\) be the ordinary FK law with a single wired exterior, i.e. every fixed exterior bond open. Sum the Dobrushin weights over \(X\) using (1). The result is
\[
 \Pr(\mathcal I)\ \propto\
       \left(\frac{1-p}{p}\right)^{|I|}
       q^{\kappa(\mathcal I)-1}
       \phi_{\rm w}\!\left(A(\mathcal I)\text{ all open}\right).     \tag{2}
\]
Indeed the contribution under \(\phi_{\rm w}\) of a closed set \(X\) is proportional to \(p^{|R|-|X|}(1-p)^{|X|}q^{\kappa(X)}\). Fixed boundary color factors are independent of the chosen interface. In particular the replacement of two exterior colors by one in this last probability is exact.

For the infinite cylinder use (2) as a ratio for any two specified finite interface modifications of the exterior seam. The events for these interfaces specify finitely many edge values. Both configurations are possible in every sufficiently tall truncation. Their component counts stabilize once all their random faces are included. The FK–Potts law has the fixed-width limit of MATCH §2, and the single-wire law has the same type of limit. All prescribed admissible finite patterns have positive probability in the limit. For instance, for an interface force the spins touching its specified open bonds to agree with a coloring of the components of its complement, then impose the specified bond values. Finite energy gives a positive lower bound independent of the truncation. Thus (2) holds for ratios in the cylinder as well.

## 2. Local expression for the last factor

Use a fixed translation-invariant lexicographic order on the bond midpoints of the infinite cylinder. The set \(A=A(\mathcal I)\) is finite. Write the logarithm of the last factor of (2) as
\[
    \sum_{e\in A} \ell(e,A),
    \qquad
    \ell(e,A)=\log\phi_{\rm w}(e\text{ open}\mid
                       f\text{ open for } f\in A,\ f<e).
\]
The terms are bounded uniformly for large \(\beta\). Two terms agree to error \(Ce^{-cr}\) if \(A\) and the second such set agree in the radius-\(r\) neighborhoods after matching the two bonds by vertical translation. This is the local comparison of MATCH §1 applied with the common earlier opens. The physical sides agree under the translation. For completeness we check the case of an exceptionally large comparison radius.

For a clipped box meeting at most three horizontal sides, an artificial vertical face still joins the artificial end planes, and the connected-boundary proof applies directly. Equivalently, before reaching a radius of twice the cylinder width one may cap the comparison radius at one sixth of the width and adjust the exponential rate.

When the comparison box crosses all four sides of the cylinder, the uncertain boundary consists of just the artificial top and bottom end planes. Run the exploration of MATCH §1 inward from each of these two connected planes. Declare failure if either exploration inspects the central slab of radius \(r/3\). The probability of failure is at most \(Ce^{-cr}\) by the same closed-witness path count. This time the number of possible starting points is at most \(C(r+1)^2\), absorbed in the bound.

On success the entire central slab is free of inspected vertices. Consider first the top exploration alone. The geometric component of the central slab after deleting the top bad set has a frontier wired together by inspected open stars as in MATCH §1. This frontier meets the sleeve by following a vertical line in the sleeve to the top end. The same holds at the lower end. After both explorations the two frontiers of the central component are unchanged. Indeed any path from the upper part to the central slab avoiding the top bad set can be stopped at its first entrance into the slab, before seeing the lower exploration. Likewise for the lower part. Both frontiers are thus wired to the same fixed sleeve. The conditional laws of the remaining edges of the central component agree in the two samples. This proves the exponential comparison also for radii larger than the cylinder width.

## 3. Applying the comparison

Use the exceptions and separated translations of RIM §4. A bounded neighborhood of every exceptional true face affects only a bounded number of entries of \(A\). Outside these entries and their counterparts the remaining bond lists match under the translations. Indeed the immediate-neighbor sets of pieces with distinct translations stay disjoint by separation. At most \(CL\) entries need be left unmatched. This includes any coincident entries at an exceptional face, by dropping both copies of each such pair. The moving entries still have multiplicity bounded by \(C(1+d(a,P))^2\) at a column \(a\), and entries with different shifts are at distance at least \(d(a,P)-C\) from a moving entry in that column.

Use the local expression above. Differences at matched entries are bounded by summing the exponential kernel from that entry to unmatched entries and to entries with a different shift, in both pictures. Matched stationary pairs with the same shift do not contribute. The first sum costs \(O(L)\) by three-dimensional summability per unmatched entry. In each remaining pair at least one entry moves. Sum over its partners first and then over columns, obtaining at most
\[
               C\sum_a (1+d(a,P))^2 e^{-c'd(a,P)}\le C' L.
\]
The component factor in (2) costs \(O(L)\) by restricting gradient coordinates exactly as in RIM §4. Finally
\(\log[(1-p)/p]=-\beta-\log p\), and the area difference is \(O(L)\). This proves RIM (3), uniformly in the outer radius and for the same condition \(H\).
