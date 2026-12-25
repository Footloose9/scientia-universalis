# Architectural findings register

Baseline: f83f6eb24fe3d1d66917feed80e05f44158ddecf.
Hosted validation: https://github.com/Footloose9/scientia-universalis/actions/runs/51722038712

A passing suite establishes only the exercised behavior. Close a finding only with a pinned implementation, adversarial evidence and explicit residual limitations.

| ID | Finding | State | Closure evidence required |
|---|---|---|---|
| F01 | Rejected decisive results escape store | corrected | b42d15e; adversarial fixture 21fc522; baseline CI |
| F02 | Quadratic verifier adjacency allocation | corrected | 54d970a; baseline CI; worst-case time remains quadratic |
| F03 | Solver-controlled proof acceptance | corrected for graph semantics | f1c764c; c6c15ab; baseline CI; no process isolation |
| F04 | Recovery and proposition continuity | partial | c5a47a3, 95713f3; test interruption inside solver and concurrent coordination |
| F05 | Persisted branch states trusted | open | reverify states and repair dominance before reuse |
| F06 | Logical dependency retrieval scans compatible universe | partial | 84263ef; indexed premise inclusion and measured scaling |
| F07 | Telemetry lacks version/environment separation | open | versioned measurements, comparative controlled trials |
| F08 | Single production solver | open | independent alternative and comparative benchmark |
| F09 | Portable proof packets | partial | 878572c; compact UNSAT witnesses and external consumer verification |
| F10 | Graph-specific semantics | open | typed domain contracts and independently governed verifiers |
| F11 | Recovery ranking lacks evidence provenance | open | justified revisions, dependency impact and discriminating observations |
| F12 | Symmetry/decomposition | open | sound reductions and falsification fixtures |
| F13 | Cross-repository consumption | open | pinned external execution and independently verified results |
| F14 | Resource-aware scheduling | open | resumable obligations and measured resource policy |
| F15 | Malformed cache JSON can disrupt expression index | open | corruption isolation and migration tests |
| F16 | Solver exceptions and telemetry failures can interrupt orchestration | open | typed failures, fallback and durable failure evidence |
| F17 | Checkpoint status is not proof authority | open | reverify completion before reporting completeness |
| F18 | No active evidence acquisition | open | discriminating observation selection with explicit uncertainty |

No claim of universal reasoning, optimal scheduling or autonomous operation is established.
