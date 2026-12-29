# Bilinear coordinate-invariance falsification ledger

This ledger is tied to the bounded `bilinear-coordinate-invariance` connection. It contains one exact congruence-invariance replay and four premise-boundary controls.

The positive case transforms both vectors by the same invertible matrix (P) and transforms the form as (H=P^TGP). The boundary controls use a singular matrix, the wrong congruence orientation, a one-sided coordinate change, or an ordinary Euclidean norm that is not preserved by a general basis change.

All controls are replayed by `tests/test_bilinear_coordinate_invariance_ledger.py`. The accepted result is scalar invariance of the finite bilinear evaluation, not a general tensor-calculus implementation or a claim that arbitrary coordinate norms are invariant.
