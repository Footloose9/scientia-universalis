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
Python 3.10+; standard library only.

```sh
python examples/resistive_network.py
python -m unittest discover -s tests -v
python -m http.server 8000 --directory docs
```

Visit http://localhost:8000 for the atlas.

## Evidence and licensing
This is an initial research foundation, not an exhaustive encyclopedia or an endorsement of every upstream claim. Published claims, supplied proofs, independently checked statements, finite computations and empirical evidence are distinct.

Original project materials are Apache-2.0 licensed. Linked materials retain their own rights and attribution. No upstream collections or private research are copied into this seed release.
