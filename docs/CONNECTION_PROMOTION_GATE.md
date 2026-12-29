# Connection promotion gate

The connection promotion gate mechanically validates every falsification ledger referenced by `docs/data/connections.json`.

For each linked ledger:

- `in_scope` cases may be accepted as bounded evidence fixtures;
- `outside_premises` cases must be refused as evidence for the bounded connection;
- every recorded `expected.promotion` value must equal the classification-derived decision;
- every outside-premise case must name the premise it violates;
- the ledger's `connection_id` must match the connection record that references it.

The validator in `examples/connection_promotion.py` scans the catalogue and returns per-connection counts. It does not prove the mathematics, validate physical models, or establish empirical truth. Existing replay tests remain responsible for executing the positive and boundary fixtures.

The adversarial tests mutate ledger and catalogue data in memory to confirm that mismatched dispositions, missing premise boundaries, wrong connection bindings, and omitted or malformed references fail closed. Connections without a declared falsification ledger remain outside this gate until they are explicitly qualified.
