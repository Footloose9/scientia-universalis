# Scientia Universalis

An independent open scientific atlas connecting mathematics, physics, formal proofs and reproducible computation.

## Mission
Federate scientific libraries rather than duplicate them. Preserve source revisions, assumptions, units, uncertainty, evidence, and the limits of cross-domain transformations.

- [Scientific atlas](https://footloose9.github.io/scientia-universalis/)
- [Pinned source catalogue](docs/data/sources.json)
- [Cross-domain connections](docs/data/connections.json)
- [Knowledge model and roadmap](docs/knowledge-model.md)
- [Contributing](CONTRIBUTING.md)

## Reproduce locally
Python 3.10+; the runtime examples use the standard library. Node.js is required for the atlas syntax check.

The validation commands below match the hosted workflow:

```sh
python examples/resistive_network.py
python3 -B -m unittest discover -s tests -v
node --check docs/atlas.js
python -m http.server 8000 --directory docs
```

Visit http://localhost:8000 for the atlas.

## Evidence and licensing
This is an initial research foundation, not an exhaustive encyclopedia or an endorsement of every upstream claim. Published claims, supplied proofs, independently checked statements, finite computations and empirical evidence are distinct.

Original project materials are Apache-2.0 licensed. Linked materials retain their own rights and attribution. No upstream collections or private research are copied into this seed release.

## Expanded atlas (v0.2)

- [Scientific landscape](docs/data/landscape.json)
- [OpenAI Math catalogue](docs/data/openai-math.json): 379 families, 748 manuscript references and 252 family scope documents at the pinned public revision.
- [Selected publisher correction notices](docs/data/openai-math-history.json)
- [Graph diffusion and consensus example](examples/graph_diffusion.py)

Regenerate the public reference catalogue with python tools/build_openai_catalogue.py PATH_TO_PUBLIC_CLONE FULL_COMMIT docs/data/openai-math.json. Catalogue membership and formalization documentation are not proof verification. MSC2020 and APS PhySH are linked, not copied. License metadata NOASSERTION remains unresolved for redistribution.

## Structural invariants (v0.3)

Four new reproducible cross-domain examples cover Fourier transforms, graph relabeling, bilinear coordinate invariance, and joint information. See [derivations and limitations](docs/structural-invariants.md). All use exact finite arithmetic, not empirical proof or validation of OpenAI research claims.

## Variational principles and certificates (v0.4)

Four new connections cover quadratic variational minima, reversible Hamiltonian integration, exact primal-dual and infeasibility certificates, and discrete entropy ordering. See [derivations and scope](docs/variational-certificates.md). These are exact elementary examples, not verification of advanced upstream research claims.

## Composed scientific relationships (v0.5)

Four new records connect prior examples through exact spectral diffusion, entropy of conserved mass, coordinate-transformed Hamiltonian evolution and transported optimization certificates. See [derivations and boundaries](docs/composed-transfers.md). Dependency references describe the supporting atlas records; they are not a general formal proof graph. The examples explicitly show where invariants fail to transfer.

## Bounded graph structural profiles (v0.6)

The [bounded graph structural profile](docs/graph-profiles.md) example adds exact screening invariants and a small-graph canonical code for distinguishing relabeling from genuinely different topology. It rejects unsupported graph forms and keeps profile agreement separate from proof of isomorphism. The canonical operation is factorial and limited to eight nodes by default.

## Bounded partial-graph completion (v0.7)

The [bounded graph completion](docs/graph-inference.md) example enumerates every simple-graph completion consistent with required and forbidden edges within explicit node and candidate limits. It reports whether the observations leave one completion or preserve multiple candidates. Ambiguity is retained; the operation does not infer that an unobserved edge exists.

## Bounded graph symmetries (v0.7)

The graph capability now includes a bounded exact automorphism count: a reproducible measure of how many node relabelings preserve a finite graph's edge set. It remains factorial, deliberately small-graph only, and separate from claims of graph identity or hidden-topology inference.
