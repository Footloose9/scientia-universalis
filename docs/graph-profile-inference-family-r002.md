# Graph profile and inference family R002

This family expands the bounded `scientia-graph-falsifiers-r001` ledger over
91 exact finite fixtures.

The first family exhausts all 64 simple graphs on four labeled nodes. For a
fixed vertex permutation, both the inexpensive structural profile and the
bounded canonical code remain invariant. The canonical code is the exact
bounded identity check; the profile remains only a screening descriptor.

The second family exhausts all 27 assignments of required, forbidden, and
unknown status to the three possible edges of a three-node graph. Every
completion is retained, the count is exactly (2^u) for (u) unknown edges,
and a unique result is reported only when no edge remains unknown.

The four R001 boundary cases remain explicit and refused: profile collisions
do not establish isomorphism, partial observations remain ambiguous,
contradictory observations raise an error, and enumeration beyond the
candidate bound is refused.
