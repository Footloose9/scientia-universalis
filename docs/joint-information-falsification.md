# Joint-information falsification ledger

This ledger is tied to the bounded `joint-information` connection. It contains one exact finite counterexample and four premise-boundary controls.

The positive case compares the uniform binary cube with the uniform even-parity triples. Every one- and two-coordinate marginal agrees, while the full joint supports and entropies differ. The boundary controls remove uniformity, leave the binary domain, omit required projections, or treat equal entropy as proof of equal joint information.

All controls are replayed by `tests/test_joint_information_ledger.py`. The result is a finite marginal-versus-joint distinction, not an identification of Shannon entropy with thermodynamic entropy.
