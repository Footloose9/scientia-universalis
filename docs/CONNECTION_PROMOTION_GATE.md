# Connection promotion gate

The graph-diffusion falsification ledger uses a mechanical disposition rule:

- `in_scope` cases may be accepted as bounded evidence fixtures;
- `outside_premises` cases must be refused as evidence for the bounded connection;
- every recorded `expected.promotion` value must equal the classification-derived decision;
- every outside-premise case must name the premise it violates.

The validator in `examples/connection_promotion.py` enforces this metadata boundary and returns counts. It does not prove the mathematics, validate physical models, or establish empirical truth. The existing replay tests remain responsible for executing the positive and boundary fixtures.

The adversarial tests mutate the ledger in memory to confirm that an outside-premise case claiming acceptance, an in-scope case claiming refusal, a missing violated premise, or a wrong connection binding fails closed.
