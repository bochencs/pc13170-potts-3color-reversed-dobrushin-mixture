# A flat Dobrushin interface at a perforated separator

We use the coordinates and parameters of GADGET.md. Place height 0 of the dual lattice between spin levels \(z=0,-1\). A horizontal face \(h(a,t)\) at planar column \(a\) closes the bond from \(z=t-1\) to \(z=t\). Use an infinite vertical cylinder of square horizontal radius \(m\ge 3n+100\), with exterior colors 1 above and 2 below the dual plane. The FK parameter is \(1-e^{-\beta}\), with \(q\ge3\) fixed and \(\beta\) sufficiently large.

## 1. A conditional estimate

Set \(Q=[-n,n]^2\cap\mathbb Z^2\). Keep all sites on both levels \(0,-1\) over \(Q\). At a column in the horizontal nearest-neighbor exterior boundary of \(Q\), keep just the site at 0 if the coordinate sum is even, and just the site at \(-1\) otherwise. Elsewhere outside \(Q\) in the cylinder, delete both levels. All other levels are kept. Let \(H\) be the faces dual to **all** bonds incident to the deleted sites, including bonds to fixed exterior spins. We also write \(H\) for the event that these bonds are closed. In the Edwards–Sokal law this removes the incident interactions exactly. The deleted spins become irrelevant independent uniforms.

Write \(\mathcal I\) for the full FK interface. We establish the following estimates uniformly in the outer radius \(m\).

* Under the conditional law given \(H\), except with probability at most \(e^{-cn}\), the boundary wall and the groups attached to it are absent from the square of radius \(n/2\). After erasing the other wall groups, the remaining interface is the flat plane at height 0 throughout this smaller square.
* For any prescribed distinct ordinary groups not attached to the boundary wall, the probability that all occur as such groups, conditional on \(H\), is at most \(\exp[-(\beta-C)\sum_F M(F)]\). Here \(M\) is the total wall excess defined below. The same estimate holds for the ordinary cylinder without \(H\), using all groups.
* A group of excess \(l\) has enlarged projection of diameter at most \(Cl\). There are at most \(C^l\) such groups covering a prescribed column with this enlarged projection or its filled hull. At any column of the smaller square, the heights of all interface faces projecting onto or touching that column are bounded in absolute value by
\[
             C\sum_{F\colon a\in {\rm hull}(F)} M(F),                       \tag{1}
\]
outside the exceptional event. The hull here fills bounded complementary components of the enlarged projection. In the ordinary cylinder this bound holds everywhere without the exceptional event.

Constants may depend on \(q\), and \(C\) can be taken independent of large \(\beta\). Group occurrence refers to standardized walls. The groups used here have a slightly enlarged adjacency rule.

## 2. Standard walls and the fixed part

We specify the inputs used from Chen–Lubetzky, *Extrema of 3D Potts interfaces*, arXiv:2306.12560v3, §§1–2, which recall Gielis–Grimmett. The interface consists of the edge-connected component of closed dual plaquettes containing the exterior seam. We include the fixed exterior seam when discussing connectivity. Its fixed contribution is omitted in finite weights. The interface alone separates the upper and lower exterior. If all other edges are opened, each column still has at least one horizontal interface face. This also follows by going up and down the column and then sideways above and below the finite interface.

The semi-extended interface \(\mathcal I^*\) adds all horizontal faces sharing an edge with an interface face. A ceiling face is a horizontal face unique in its column in \(\mathcal I^*\). All other faces form walls by connectivity through even a point. A wall \(W=(A,B)\) records its true and its added faces. By Lemmas 2.5, 2.7, 2.10 of the cited paper, distinct walls have projections that do not even touch. Standardized walls with such projections specify the interface bijectively. For
\[
    M(W)=|A|-\#\{\text{planar squares in the projection of }W\}
\]
we have \(|W|\le70M(W)\). All vertical wall faces contribute to \(M(W)\). Each projected square contributes the number of true horizontal faces there minus one.

We recall consequences of the standardization. In the one-wall picture the exterior ceiling has height 0. Each component off the projected wall has a constant ceiling height. Inserting an interior wall translates its one-wall picture vertically to match the enclosing ceiling. Thus deletion of any subfamily keeps the other standardized walls and changes their positions only by vertical translations. The height changes are constant on each connected region off the projections of the changed walls. One can see this by inserting walls from the outside in. Each insertion adds a constant offset on each complementary component and replaces the flat part on the footprint by the wall itself. In particular, erasing a wall changes heights only on its footprint and bounded complementary components. The height offsets are at most \(C|W|\), by connectivity and adjacency to the surrounding ceiling. These observations also apply to replacing one wall by another with a different footprint when all retained standardized walls are admissible in both pictures.

The unconditioned interface weight, by Proposition 2.11 there, is proportional to
\[
 e^{-\beta|\mathcal I|}(1-e^{-\beta})^{|\partial\mathcal I|}
 q^{\kappa_{\mathcal I}}\exp\!\left(\sum_{f\in\mathcal I}g(f,\mathcal I)\right).
                                                               \tag{2}
\]
Here the boundary uses edge adjacency, and \(\kappa\) counts the components when only interface edges are closed. The function \(g\) is bounded by \(C\), and the difference at two faces with translated interface neighborhoods agreeing to distance \(r\) is at most \(Ce^{-cr}\). Constants are uniform in the cylinder and in large \(\beta\).

The deleted vertices are connected to the outer rim through deleted vertices. Their dual cubes have connected surfaces, adjacent ones sharing a face. Thus \(H\) joins the exterior seam and the conditioning is exactly \(\mathcal I\supset H\). Formula (2) applies with a common new normalizer. Every exterior column inside the cylinder has at least two horizontal faces in \(H\), including the seam face. They and all the other faces in \(H\) form part of one wall \(G\), called the boundary wall. Every face whose projection touches one of these exterior column squares, if a wall face, belongs to \(G\) by disjointness. All other walls are ordinary and lie inside \(Q\). The standardized boundary wall has its actual height. No ordinary wall can enclose it.

The reference interface consists of \(H\), the fixed exterior seam, and \(h(a,0)\) at every \(a\in Q\). It separates the two sides, is edge-connected and has no ordinary walls. Indeed, off the rim only the flat seam remains inside. At the rim every extra semi-extended face or vertical face touches the boundary wall projection. The reference boundary wall may extend a bounded distance into \(Q\).

## 3. Groups and counting

For each ordinary wall \(W\), at each planar unit square \(a\) let \(N(a,W)\) count faces of \(W\) whose projection touches the closed square \(a\). Thus \(\sum_a N(a,W)\le9|W|\). Enlarge the footprint by taking the union, over \(N>0\), of the planar squares of sup radius \(\lceil20\sqrt{N(a,W)}\rceil\) about \(a\), in lattice units. Take components of ordinary walls under contact or nearest adjacency of these enlarged footprints. These are the groups \(F\), with \(M(F)=\sum_{W\in F}M(W)\). With conditioning, mark a group as attached if its enlarged projection touches the raw projection of \(G\) or the belt of width ten along \(\partial Q\). Without conditioning mark none. In particular we never enlarge a remote exterior column of \(G\) according to its multiplicity.

An enlarged group is connected, contains at most \(CM(F)\) squares and has diameter at most \(CM(F)\). For a specified square the number of groups of excess \(l\) containing it in their enlarged projection is at most \(C^l\). First choose the connected planar set of at most \(Cl\) squares, then the subset of canonical roots for the walls, for instance the lexicographically least projected square of each. In case a wall is specified by an edge use an incident square and a bounded orientation tag. The roots can be chosen distinct since the footprints do not touch. Distribute the total excess among those roots by a composition. At each root a wall of excess \(j\) has at most \(C^j\) choices. Its at most \(70j\) faces form a connected set with two possible labels per face, and the initial face has height at most \(Cj\) in standard position. The connected-set bound follows by a traversal of a spanning tree in the bounded-degree contact graph. Allowing a root within \(Cl\) of a prescribed square absorbs a polynomial factor and also bounds the number whose filled hull contains it.

## 4. Comparing translated pieces

Here is the estimate needed to avoid paying for the area of a flat terrace or for an arbitrarily large exterior region. We compare two interfaces \(\mathcal I,\mathcal J\) obtained by the replacements in §2. Use a planar set \(P\) of at most \(L\) squares that covers the regions where the walls themselves change. The following precise conditions suffice.

1. Remove from both interfaces a total of at most \(CL\) true faces. The remaining pieces correspond by vertical translations, one translation on each complementary component of \(P\). Unchanged exterior faces may also remain over \(P\) if they stay fixed.
2. Distinct remaining pieces with different translations are more than four lattice units apart horizontally, both before and after translation. For every translated face at column \(a\) with nonzero shift, all remaining faces within planar distance \(d(a,P)-2\) have the same shift. At each such column there are at most \(C(1+d(a,P))^2\) moving faces. Assign a vertical face to either incident square by a fixed convention.

Then
\[
 \log\frac{\Pr(\mathcal I)}{\Pr(\mathcal J)}
      \le -\beta\big(|\mathcal I|-|\mathcal J|\big)+CL.               \tag{3}
\]
Probabilities may both be conditioned on \(H\). For the boundary size term in (2), removing the exceptional faces changes the count by at most \(CL\) by bounded degree. The translated pieces have identical boundary counts by separation.

To check the component factor, work in the whole lattice with the exterior included. Over \(\mathbb F_2\), gradients supported on the closed faces have dimension \(\kappa-1\). Indeed label each component by a bit and quotient out the common constant. Equivalently, bond variables supported there must sum to zero around each elementary square. This description is exact by filling finite loops with unit squares, then integrating along paths. The exterior seam is included, so gradients across that seam are allowed. Setting the exceptional coordinates to zero loses at most \(CL\) dimensions. On the remaining coordinates the square relations are identical up to translations, by separation. This bounds the component-count difference by \(CL\), including when some of the deleted sites are isolated.

For the last factor in (2), removing exceptional faces from a local comparison costs at most \(CL\). More explicitly, in the comparison at a paired face \(f,f'\), any differing face \(b\) of either local picture can be charged \(Ce^{-c\,{\rm dist}(f,b)}\), using \(f'\) for the second picture and reducing \(c\) if necessary. The sum of these charges bounds the difference by exponential locality. For exceptional \(b\), summing over all \(f\) or \(f'\) costs a constant per \(b\), by three-dimensional lattice summability. All remaining differences come from pairs of faces with unequal translations, in one of the two pictures. Matched stationary pairs create no discrepancy. At least one member of each contributing pair moves. Sum first over its partners. For a moving face in column \(a\), this costs at most \(Ce^{-c'd(a,P)}\), independently of their number per column. Thus the total is at most
\[
 C\sum_a (1+d(a,P))^2 e^{-c'd(a,P)}\le C'|P|.
\]
The bound follows by summing the kernel about each square of \(P\). This proves (3). In particular, there is no condition on the multiplicity of **stationary** faces on the exterior.

For a first use delete any collection of prescribed unattached groups. Take the raw footprints of their walls, including all squares touching their projections, and a buffer of four squares about them as \(P\). Its size is \(O(\sum M(F))\). No other wall touches the buffer, by enlargement and the attachment rule. Remove all true faces there and any incident vertical faces in both pictures for the comparison. Their number is \(O(\sum M(F))\) by the wall area bound and one horizontal face per remaining column. If needed, include one more layer of singletons in the removal to implement the buffer convention. The remaining pieces translate as in §2 and are horizontally separated where shifts differ. Only ordinary walls and ceilings can move. A retained ordinary wall with \(N(a,W)>0\) has its enlarged footprint disjoint from the deleted groups. Therefore \(N(a,W)\le C(1+d(a,P))^2\). At most a bounded number of walls can contribute at one square by disjointness of projections. The area decreases by exactly \(\sum M(F)\), and prescribed standardized groups can be reinserted uniquely. Formula (3) and summation over the images prove the joint ordinary-group bound in §1. This proof includes the cylinder without \(H\).

## 5. Removing the excess near the opening

We now compare the boundary wall to the reference while preserving the distant random part of the exterior. In the following counts use the actual boundary wall, or equivalently the interface after erasing all ordinary walls. Denote the latter by \(\mathcal B\). It contains \(H\), and all its non-ceiling faces belong to \(G\).

* In \(Q\) count the true horizontal faces beyond one per column. Count also all true vertical faces incident to a column of \(Q\) except those in \(H\). Denote the total by \(k_i\).
* The other variable exterior faces are the true horizontal faces outside \(Q\) and the vertical faces between two exterior columns, excluding \(H\) and the fixed exterior seam. Take components of these extra faces under planar adjacency at distance at most six, using their projected squares or edges. Select every component coming within six of \(Q\). Call the selected exterior faces \(E\), and put \(k_e=|E|\).
* Let \(k_a\) be the sum of the excesses of all attached groups in the original interface. Set \(K=k_i+k_e+k_a\).

Replace \(\mathcal B\) by the reference plus all unselected exterior faces. This is still an interface. It separates the sides since it contains the reference. Each retained component is edge-connected to the fixed part, in the following sense. Starting at any retained face, follow an edge-contact path in the old true interface up to its first meeting with \(H\) or the exterior seam. It cannot reach a selected face or enter \(Q\) before then by the planar distance rule. Thus all retained faces stay connected. This new one-wall picture has no ordinary walls, since only the flat plane remains in \(Q\) away from the immediate rim. Restore all standardized ordinary walls of the unattached groups. Their projections stay outside the new boundary wall, so this is admissible. Call the result \(\mathcal J\). The exact area gain is
\[
                  |\mathcal I|-|\mathcal J|=K.                      \tag{4}
\]

We give the geometric size bounds for this operation. Inside \(Q\), apart from a strip of width two along its boundary, at most \(Ck_i\) squares touch the projection of \(G\). To see this first mark columns with more than one true horizontal face in \(\mathcal B\) and columns incident to a true vertical face. Away from the strip these cost at most \(C k_i\), even with one layer of neighbors. A remaining column and its neighbors have singleton horizontal faces. Adjacent singleton heights must coincide unless a true vertical face separates the columns. Otherwise a site above one cut and below the other, together with the two vertical rays and a horizontal bond, joins the two exterior sides in the graph with only interface bonds closed. Hence no additional horizontal face in \(\mathcal B^*\) occurs in the remaining column. It is a ceiling. The number of true faces of \(G\) over \(Q\) or crossing its edge is at most \(C(n+k_i)\), by the same count, allowing the \(O(n)\) forced vertical faces at the rim. The added wall faces there cost at most \(C(n+k_i+k_e)\). They are adjacent to true faces, and all exterior extra faces close enough are selected.

For (3) use the interior part of the old boundary wall footprint, the rim belt, the raw footprints of the attached groups, and the projections of \(E\). Include four-square buffers into \(Q\) about the old interior wall footprint and attached wall footprints. Thus \(|P|\le C(n+K)\). We may use the whole width-ten belt on the interior side. On that belt and these buffered interior footprints, remove all true faces for the comparison, including vertical faces meeting them. There are at most \(C(n+K)\) such faces since the unattached groups have their enlargements disjoint from the indicated raw footprints and the belt. At the outer edge of \(Q\) also remove \(E\) and the changed crossing faces. The exterior stays fixed otherwise. The boundary wall and attached walls have disappeared inside the complementary regions of \(Q\), so there the remaining pieces move by translations as in §2. The buffer separates distinct translations. The enlarged projections of unattached groups avoid the raw changed interior footprints and belt, giving the required quadratic multiplicity bound on moving faces. With \(L=C(n+K)\), (3) yields
\[
           \Pr(\mathcal I\mid H)
               \le \Pr(\mathcal J\mid H)\exp[-\beta K+C(n+K)].       \tag{5}
\]

## 6. Counting the preimages

For any prescribed output and integer \(K\), there are at most \(\exp[C(n+K)]\) inputs. We detail the count, since encoding an arbitrary outer wall would give a bound depending on \(m\).

First encode a connected planar set of at most \(C(n+K)\) squares containing the rim belt, the interior squares touching \(G\), the projections of \(E\), and the enlarged projections of attached groups. It can be rooted at a prescribed rim point. Indeed \(G\) is connected to the outside, each selected exterior component can be joined to the rim by filling its bounded planar gaps, and each attached enlargement touches the interior footprint or the belt, or crosses the belt on its way outside. The bounds in §§3 and 5 give the stated size even after filling these gaps and thickening by a fixed number of squares. There are at most \(\exp[C(n+K)]\) possibilities. As in §3, root and encode the standardized walls of the attached groups within this set, at the same exponential cost.

For the boundary wall, erase the ordinary walls in the output to read all the retained exterior faces. In the input record the following actual faces with labels:
* the true faces of \(G\) over \(Q\) or crossing its edge, and \(E\),
* the added faces of \(G\) over \(Q\) and those in the exterior within planar distance two of \(Q\) or \(E\).

The record has size \(O(n+K)\). In the indicated exterior neighborhood unselected extras are absent, so possible added faces are bounded by the incidences on \(H\), the seam, selected extras and interior true faces at the rim. In particular all such interior true faces **at the rim** are counted with multiplicity at most one per rim column plus \(k_i\). Outside the recorded neighborhood the exterior part of the semi-extended interface is known from the output.

For clarity, the recorded three-dimensional positions also have an exponential count. Use as fixed roots the faces of \(H\) and the fixed exterior seam projecting within a bounded distance of the encoded planar set. There are \(O(n+K)\) roots because the forced thickness is bounded. Every component of the recorded faces under point contact meets or touches these roots. In fact follow a path within \(G\) up to the first unrecorded face. A true unrecorded neighbor can only be forced, by the gap of six to any retained extra. An unrecorded added neighbor just outside the recording region is adjacent to a forced true face. It cannot be generated by a retained extra, again by the gap, nor by a recorded extra or a true face over \(Q\), by the width two. In this last case allow contact distance two to a root. Using this bounded-degree adjacency, one may encode a forest over the prescribed roots by selecting active roots and distributing the total record size among them. A rooted connected set of size \(j\) with its face labels costs at most \(C^j\) possibilities. This proves the count without any choice of an absolute vertical height far from the roots. When the exterior seam is included in a wall convention, its known faces need no recording.

The record recovers \(G\) entirely in its actual, hence standardized, position. In fact the exterior is known as just explained, the interior portion of \(G\) is recorded, and unrecorded interior ceiling levels follow by reconstruction. Reinsert the attached walls from the record and the remaining standardized ordinary walls from the output. The standard-wall bijection gives a unique input.

Summing (5) with this count shows, for each fixed \(\epsilon>0\) and all large enough \(\beta=\beta(q,\epsilon)\) or larger,
\[
   \Pr(K\ge\epsilon n\mid H)
        \le \sum_{j\ge\epsilon n}\exp[-(\beta-C)j+Cn]\le e^{-cn}       \tag{6}
\]
for all sufficiently large \(n\). No cost depending on the outer cylinder area occurs here.

## 7. Fixing the height

Choose a sufficiently small absolute \(\epsilon>0\) and suppose \(K<\epsilon n\). The boundary wall footprint cannot reach the square of radius \(3n/4\). A connected projection from the boundary up to that depth would meet at least \(cn\) interior squares outside the rim strip, contrary to the \(Ck_i\) bound. Enlarged attached groups have total diameter \(O(k_a)\) and touch this footprint or the belt. They cannot reach or enclose any point of the square of radius \(n/2+2\) for large \(n\). In \(\mathcal B\) this central square has one constant ceiling height \(t\).

In the rows \(|y|\le n/3\), discard any row meeting a multiple horizontal column in \(Q\), a vertical face counted by \(k_i\), or an extra horizontal face over its left neighboring guard column \((-n-1,y)\). This discards at most \(2k_i+k_e\) rows. Select two consecutive remaining rows. Their singleton cuts are at the same height \(t\) all the way to the leftmost column of \(Q\), by the ray argument of §5. At one guard, \(z=0\) is kept. Its ray upward is open in the graph with only interface bonds closed, as is its bond to the adjacent interior site. Thus that site lies above the cut, giving \(t\le0\). At the other guard, \(z=-1\) is kept with an open downward ray and bond into \(Q\), giving \(t\ge0\). Hence \(t=0\). This is why deleting both layers everywhere up to the opening would be insufficient.

Restoring the attached groups leaves that central plane unchanged. Restoring any other group affects heights only on the filled projected hull and by at most \(CM(F)\), as in §2. The enlargement includes neighboring vertical faces. This proves (1) and all the estimates of §1. The ordinary-cylinder statement follows from the same reconstruction starting at the flat plane with no boundary wall.
