# Connection evidence contract

The entries in `docs/data/connections.json` are bounded transfer records, not universal scientific claims. Each record must preserve enough information for a reviewer to distinguish a finite computation or derivation from a broader assertion.

For every connection, the contract requires:

- a unique identifier, title, status, source model, target model and statement;
- an explicit mapping between source and target terms;
- non-empty premises and claimed invariants;
- a non-empty `non_transfer` list naming excluded interpretations, conditions or generalizations;
- evidence with a kind, reproducible script, reproducible test and bounded scope;
- recorded inputs and expected outputs;
- valid dependency references when `depends_on` is present.

The `non_transfer` list is the minimum falsification boundary for the connection record. It does not prove that the listed exclusions are exhaustive. A stronger falsifier belongs in a dedicated ledger or test fixture, such as `docs/data/graph_falsifiers.json`.

The contract deliberately does not infer scientific correctness from field presence. It checks metadata completeness and referential integrity so that claims remain reviewable and bounded. It does not replace mathematical proof, empirical validation, or independent reproduction.
