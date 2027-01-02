# Open-Source Conformance Declaration

Status: working repository declaration; not a certification of scientific correctness.

This repository adopts the [Open Source Conformance Standard](https://github.com/Footloose9/agent-conformance-lab/blob/main/docs/OPEN_SOURCE_CONFORMANCE_STANDARD.md) for source provenance, reproducible computation, formal reasoning, and cross-domain knowledge integration.

## Repository identity and scope

Scientia Universalis is an independent open scientific atlas connecting mathematics, physics, formal proofs, and reproducible computation. Its purpose is to federate scientific libraries and preserve source revisions, assumptions, units, uncertainty, evidence, and transformation limits.

The atlas is not an exhaustive encyclopedia, universal authority, peer-review substitute, or endorsement of every linked or indexed claim. A catalogue entry, hyperlink, or inclusion in a landscape does not establish that the underlying material is correct.

## Evidence classes

Every material entry or claim should distinguish:

- **Source record:** a public work, dataset, theorem, computation, or publisher record was located;
- **Published claim:** the source itself makes the stated claim;
- **Formal proof:** a proof is supplied and its assumptions are stated;
- **Finite computation:** a declared computation produces a reproducible result;
- **Empirical evidence:** an observation or experiment is reported with method and uncertainty;
- **Derived result:** a transformation was performed from declared inputs and method;
- **Cross-domain connection:** a relation is proposed between separately sourced materials;
- **Reproduced:** an independent rerun succeeded under declared conditions;
- **Proposed:** a future catalogue relation, computation, or interpretation;
- **Unknown:** correctness, completeness, or applicability is not established;
- **Contradicted:** a source, proof check, computation, or independent result conflicts with the claim.

These classes must not be collapsed. A published claim is not a proof. A proof is not automatically applicable outside its assumptions. A finite computation is not empirical confirmation. A proposed cross-domain connection is not an established law.

## Source and licensing provenance

Each imported or linked material should identify, where available:

- title, author or organization, and publisher;
- canonical URL or persistent identifier;
- exact release, commit, edition, or retrieval date;
- license and attribution requirements;
- assumptions, units, definitions, and domain of validity;
- corrections, retractions, or version changes;
- what was copied, transformed, summarized, or merely linked.

The project should federate external libraries rather than silently republish them. Linked materials retain their own rights and attribution requirements.

See the [2026-12-21 source catalogue metadata revalidation](SOURCE_CATALOG_REVALIDATION_20261221.md) for exact pin checks, unresolved classifiers and reference-only boundaries. See the [rights qualification index](RIGHTS_QUALIFICATION_INDEX.md) for source-bounded license evidence and remaining review boundaries.

## Reproducible computation

A reproducible example should declare:

- source revision and dependency versions;
- platform and interpreter requirements;
- command or procedure;
- expected and observed output;
- numerical precision, units, and tolerances;
- randomness or seed controls where relevant;
- failure state and known limitations.

A failed proof check, unavailable dependency, numerical mismatch, or incomplete reproduction remains part of the evidence record. It must not be replaced by a plausible result.

## Cross-domain transformation boundary

Connections across mathematics, physics, computation, or other fields must state:

- the exact source objects being connected;
- definitions and assumptions on each side;
- the transformation or analogy used;
- dimensional, semantic, or categorical constraints;
- what the connection establishes;
- what it does not establish;
- counterexamples or alternative interpretations considered.

Similarity of terminology, shape, graph structure, or narrative is a discovery lead, not proof of equivalence or causation.

## Agnostic implementation boundary

The atlas may use Python, static documents, local computation, external libraries, model-assisted tools, or other implementations. No particular vendor, model, runtime, API, language, operating system, or hosting service defines the scientific semantics.

Concrete parsers, proof checkers, data importers, renderers, or model adapters must declare their identity and revision, capabilities, input/output contract, dependencies, and failure states. The knowledge model must remain portable if an adapter is replaced.

## Integrity ledger

For material entries, maintain an evidence record containing:

```text
claim_id
source_id
claim
evidence_class
source_revision_or_date
assumptions
method
units_and_uncertainty
counter_evidence
limitations
review_status
```

The atlas does not publish a universal scientific quality score. Any maturity or review label must identify its rubric, scope, uncertainty, and exact reviewed revision.

## Contribution and correction path

Contributors should identify whether a submission is a source record, correction, proof, computation, empirical result, cross-domain connection, or documentation change. Corrections should identify the exact source and revision affected.

Security issues should follow [SECURITY.md](../SECURITY.md), ordinary contributions should follow [CONTRIBUTING.md](../CONTRIBUTING.md), and third-party material must retain its license and attribution.

## Current limitations

This declaration does not establish:

- correctness of every catalogue entry;
- completeness of the scientific landscape;
- peer review or institutional endorsement;
- validity of every formal proof or computation;
- equivalence of cross-domain connections;
- reproducibility of every linked external resource.

The exact reviewed commit controls. Subsequent source, catalogue, or computation changes require renewed review.
