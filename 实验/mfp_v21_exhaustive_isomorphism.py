#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MFP-v2.1 exhaustive finite-arithmetic and reconstruction primitives.

Exhaustive over the explicitly declared finite affine grammar: all well-defined
homomorphism coefficient matrices and all affine offsets between finite
products of cyclic groups. This is not every conceivable mathematical function.
"""
from collections import Counter
from itertools import permutations, product


def states(moduli):
    if not moduli or any(m <= 0 for m in moduli):
        raise ValueError("moduli must be positive")
    yield from product(*(range(m) for m in moduli))


def allowed_coefficients(source_modulus, target_modulus):
    return tuple(a for a in range(target_modulus)
                 if (source_modulus * a) % target_modulus == 0)


def apply_affine(x, source_moduli, target_moduli, matrix, offset):
    if len(x) != len(source_moduli):
        raise ValueError("source dimension mismatch")
    if len(matrix) != len(target_moduli) or len(offset) != len(target_moduli):
        raise ValueError("target dimension mismatch")
    result = []
    for i, n in enumerate(target_moduli):
        if len(matrix[i]) != len(source_moduli):
            raise ValueError("matrix shape mismatch")
        result.append((offset[i] + sum(
            matrix[i][j] * x[j] for j in range(len(source_moduli))
        )) % n)
    return tuple(result)


def enumerate_affine_maps(source_moduli, target_moduli):
    """Enumerate every well-defined affine map between finite cyclic products."""
    row_choices = []
    for n in target_moduli:
        row_choices.append(tuple(product(*(
            allowed_coefficients(m, n) for m in source_moduli
        ))))
    for matrix in product(*row_choices):
        for offset in product(*(range(n) for n in target_moduli)):
            yield tuple(tuple(row) for row in matrix), tuple(offset)


def search_affine_maps(source_moduli, target_moduli, observed):
    count, matches = 0, []
    for matrix, offset in enumerate_affine_maps(source_moduli, target_moduli):
        count += 1
        if all(apply_affine(x, source_moduli, target_moduli,
                            matrix, offset) == y
               for x, y in observed.items()):
            matches.append((matrix, offset))
    return count, matches


def full_mapping(source_moduli, target_moduli, matrix, offset):
    return {x: apply_affine(x, source_moduli, target_moduli, matrix, offset)
            for x in states(source_moduli)}


def fiber_profile(mapping):
    counts = Counter(mapping.values())
    return dict(sorted(Counter(counts.values()).items()))


def inverse_if_bijective(mapping):
    values = list(mapping.values())
    if len(values) != len(set(values)):
        raise ValueError("non-injective map: use quotient/fiber reconstruction")
    return {y: x for x, y in mapping.items()}


def kernel_of_linear_map(source_moduli, target_moduli, matrix):
    zero = tuple(0 for _ in target_moduli)
    return tuple(x for x in states(source_moduli)
                 if apply_affine(x, source_moduli, target_moduli,
                                 matrix, zero) == zero)


def residue_atoms(source_moduli):
    """All primitive x_i == r (mod d), for every divisor d of each modulus."""
    for i, modulus in enumerate(source_moduli):
        for d in range(1, modulus + 1):
            if modulus % d == 0:
                for r in range(d):
                    yield (i, d, r)


def condition_holds(x, atom):
    i, divisor, residue = atom
    return x[i] % divisor == residue


def pairwise_signed_sum_candidates(columns, modulus):
    """All ordered pairs, both signs, and all modular offsets."""
    if not columns:
        return
    row_count = len(columns[0])
    if any(len(col) != row_count for col in columns):
        raise ValueError("column lengths differ")
    for i in range(len(columns)):
        for j in range(len(columns)):
            for sign_i in (-1, 1):
                for sign_j in (-1, 1):
                    for offset in range(modulus):
                        values = tuple(
                            (sign_i * columns[i][r] +
                             sign_j * columns[j][r] + offset) % modulus
                            for r in range(row_count)
                        )
                        yield (i, j, sign_i, sign_j, offset), values


def relation_isomorphisms(relation_a, relation_b):
    """Exact factorial reference enumerator for small finite relations."""
    n = len(relation_a)
    if len(relation_b) != n:
        return
    if any(len(row) != n for row in relation_a + relation_b):
        raise ValueError("relations must be square and same order")
    for p in permutations(range(n)):
        if all(relation_a[i][j] == relation_b[p[i]][p[j]]
               for i in range(n) for j in range(n)):
            yield tuple(p)


def main():
    # Exhaust all 144 affine maps Z12 -> Z12 and recover 2x+8.
    observed = {(x,): ((2*x + 8) % 12,) for x in range(12)}
    tested, fits = search_affine_maps((12,), (12,), observed)
    assert tested == 144 and len(fits) == 1
    assert fits[0] == (((2,),), (8,))
    mapping = full_mapping((12,), (12,), *fits[0])
    assert len(set(mapping.values())) == 6
    assert fiber_profile(mapping) == {2: 6}
    try:
        inverse_if_bijective(mapping)
        raise AssertionError("non-injective map must not have a unique inverse")
    except ValueError:
        pass

    # Exhaust all 14,400 affine maps Z60 -> Z10 x Z12 and recover CRT embedding.
    crt_observed = {(k,): (k % 10, k % 12) for k in range(60)}
    crt_tested, crt_fits = search_affine_maps((60,), (10, 12), crt_observed)
    assert crt_tested == 14400 and len(crt_fits) == 1
    crt_map = full_mapping((60,), (10, 12), *crt_fits[0])
    assert len(set(crt_map.values())) == 60
    assert all(g % 2 == b % 2 for g, b in crt_map.values())

    # Explicit signed pairwise addition/subtraction enumeration.
    columns = ([0, 1, 2], [2, 1, 0])
    signed = list(pairwise_signed_sum_candidates(columns, 5))
    assert len(signed) == 80

    # All residue-class atoms on Z12: sum of divisor counts = 28.
    atoms = list(residue_atoms((12,)))
    assert len(atoms) == 28
    assert (0, 2, 0) in atoms and (0, 2, 1) in atoms
    assert condition_holds((4,), (0, 2, 0))
    assert not condition_holds((5,), (0, 2, 0))

    print({
        "status": "PASS",
        "Z12_affine_maps_exhausted": tested,
        "Z12_exact_fit_count": len(fits),
        "Z12_map": "y=2x+8 mod12",
        "Z12_image_size": len(set(mapping.values())),
        "Z12_fiber_profile": fiber_profile(mapping),
        "Z12_inverse": "NON_UNIQUE; quotient/fiber reconstruction required",
        "Z60_to_Z10xZ12_affine_maps_exhausted": crt_tested,
        "Z60_CRT_exact_fit_count": len(crt_fits),
        "Z60_CRT_image_size": len(set(crt_map.values())),
        "Z10xZ12_full_product_size": 120,
        "pairwise_signed_add_sub_candidates": len(signed),
        "residue_condition_atoms_Z12": len(atoms),
        "relation_isomorphism": "EXACT_REFERENCE_ENUMERATOR_PROVIDED_NOT_RUN",
        "continuous_real_search": "NOT_IN_FINITE_AFFINE_ENUMERATOR; DECLARE RATIONAL_OR_INTERVAL_BOUNDS"
    })


if __name__ == "__main__":
    main()
