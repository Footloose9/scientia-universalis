# Structural false-discovery control R003

**Status:** finite synthetic challenge; not a topology theorem or real-world inference.  
**Observed:** 2026-12-26

R003 adds a deliberately underconstrained four-node graph. Five edges are required and the sixth edge, (2,3), is unknown. The exact completion set therefore contains two graphs:

1. the required five-edge graph; and
2. that graph plus (2,3).

The accepted result is **ambiguous**, not a selected hidden edge.

## Adversarial controls

The hosted test also verifies that the implementation:

- rejects an edge that is simultaneously required and forbidden;
- rejects the same challenge when max_candidates=1;
- produces the same normalized result when an observed edge is supplied in reverse order.

These are falsifiers for three common failure modes: silently repairing contradictory observations, truncating the candidate set into an apparent unique answer, and treating label order as structural evidence.

The fixture and test use only repository-owned synthetic data. A passing result establishes exact bounded enumeration and preservation of ambiguity for this finite case; it does not establish that any unobserved edge exists in a physical, biological or other external system.
