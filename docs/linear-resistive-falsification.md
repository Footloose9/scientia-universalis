# Linear-resistive-network falsification ledger

This ledger is tied to the bounded `linear-resistive-network` connection. It contains one exact positive fixture and four premise-boundary controls.

The positive case uses positive constant resistances and fixed endpoint potentials. The boundary controls cover nonpositive resistance, an internal source, a nonlinear resistance law, and an unfixed endpoint. They are classified as `outside_premises`; they are not refutations of the stated linear steady-network transfer.

All controls are replayed by `tests/test_linear_resistive_falsification_ledger.py`. The production solver remains intentionally limited to the two-edge positive linear case.
