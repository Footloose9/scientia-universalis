# Bilinear Coordinate-Invariance Family R002

This ledger generalizes the R001 bilinear-coordinate claim without changing the original five-case ledger.

## Accepted family

The accepted family uses exact rational arithmetic over:

- three fixed invertible two-dimensional forms;
- every 2x2 basis with entries in {-1, 0, 1} and nonzero determinant;
- all 9 first vectors and 9 second vectors with entries in {-1, 0, 1}.

That produces 3 x 48 x 9 x 9 = 11,664 accepted fixtures. For each fixture, x = P u, y = P v, and H = P transpose G P. The scalar equality u transpose H v = x transpose G y is checked mechanically.

## Refused boundary controls

Four controls remain explicitly outside the premises:

1. singular basis change;
2. wrong congruence orientation;
3. one-sided coordinate change;
4. ordinary Euclidean norm transfer.

These controls are refused as promotions and are not treated as disproofs of the bounded bilinear claim.

## Evidence

- Data ledger: docs/data/bilinear_coordinate_invariance_family_r002.json
- Test: tests/test_bilinear_coordinate_invariance_family_r002.py
- Parent R001 ledger: docs/data/bilinear_coordinate_invariance_falsifiers.json
