# Structural invariants: four worked connections

These are elementary mathematical derivations and original finite reference calculations. They do not independently verify upstream research manuscripts or constitute experiments. Reproduce them with `python -m unittest discover -s tests -v`.

## Fourier transform: signal processing and periodic linear systems

For length four, define F(x)[k] = sum_j x[j] exp(-2 pi i jk/4). Its roots of unity are 1, -i, -1, i. Orthogonality of these roots gives F* F = 4 I, so the inverse is F*/4 and the squared norm in frequency coordinates is four times the original. Substitution into the finite sum yields F(a circular-convolved b) = F(a) F(b) entrywise. This is useful for periodic discrete signals and circulant linear operators. It does not imply that linear convolution without padding, continuous Fourier integrals, or arbitrary spatial boundary conditions obey the same finite formula.

## Symmetry: relabeling a physical or computational graph

A permutation matrix P satisfies P inverse = P transpose. If the weighted graph Laplacian L and state x are both relabeled, L' = P L P transpose and x' = P x. The update I - h L therefore satisfies (I - h L') P x = P (I - h L) x. Relabeling alone does not change the computation; changing the edge weights or physical boundary conditions can. This is permutation equivariance, not a proof of physical symmetry or Noether's theorem.

## Tensors: coordinate invariance of bilinear forms

Let B(x,y) = x transpose G y and let x = P u, y = P v with invertible P. Substitution gives B(x,y) = u transpose (P transpose G P) v. The scalar is invariant when both vector coordinates and the form transform consistently. This applies to bilinear forms in geometry, mechanics and linear algebra. It is not a full tensor-calculus implementation, and a general change of basis need not preserve the ordinary coordinate-wise Euclidean norm.

## Information: marginal agreement is not joint agreement

Compare the uniform distribution on the eight binary triples with the uniform distribution on the four triples satisfying x XOR y XOR z = 0. Every one- and two-coordinate projection has the same uniform distribution in both cases. The full distribution is different: the first has entropy 3 bits and the second 2 bits, since a uniform distribution on n outcomes has entropy log2(n). In the second model the third bit is determined by the first two. Hence matching pairwise statistics does not establish joint independence or full information equivalence. This finite example does not identify Shannon entropy with thermodynamic entropy; physical applicability requires its own model, units and assumptions.

## Scope

The tests use exact rational arithmetic and finite discrete inputs. They check the stated examples and failure conditions; the derivations explain the underlying identities. They do not prove correctness for every implementation or every physical system. For established libraries and broader domain support, consult the pinned source catalogue.
