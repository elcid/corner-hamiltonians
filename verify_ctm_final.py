#!/usr/bin/env python3
"""
Final verification of the CTM-modular premise for the square-lattice Ising CTM
built by exact Boltzmann summation (grouped by column-1 / row-1 states).

Claim tested (Theorem (Main) part (i), finite-size content):
    A(u) = tau(u) * Gamma(e^{-u Delta_p}) = tau(u) * e^{-u L},  L = dGamma(Delta_p)
    i.e. the log-eigenvalues of A are EXACTLY subset sums of single-particle
    levels {w_j}:   log lambda = -sum_j n_j w_j   (n_j in {0,1}).

Baxter / Peschel-Truong: in the thermodynamic limit the levels become
equidistant, w_j -> (2j-1) * Delta.  We track the approach with L.
"""
import numpy as np


def build_ctm_effective_chunked(L, K, chunk=1 << 20):
    """Grouped CTM build with chunked enumeration (memory-bounded)."""
    n_inner = (L - 1) ** 2
    n_edge = L - 1
    Nc = 2 ** n_inner
    pos = {(i, j): (i - 1) * (L - 1) + (j - 1) for i in range(1, L)
           for j in range(1, L)}
    bonds = []
    for i in range(1, L):
        for j in range(1, L):
            for (di, dj) in ((0, 1), (1, 0)):
                ni, nj = i + di, j + dj
                if ni < L and nj < L:
                    bonds.append((pos[(i, j)], pos[(ni, nj)]))
    b0 = np.array([b[0] for b in bonds], dtype=np.int64)
    b1 = np.array([b[1] for b in bonds], dtype=np.int64)
    col1_bits = [(i - 1) * (L - 1) for i in range(1, L)]
    row1_bits = [j - 1 for j in range(1, L)]

    W = np.zeros((2 ** n_edge, 2 ** n_edge), dtype=np.float64)
    for start in range(0, Nc, chunk):
        stop = min(start + chunk, Nc)
        idx = np.arange(start, stop, dtype=np.uint64)
        bits = np.unpackbits(idx.view(np.uint8).reshape(-1, 8),
                             axis=1, bitorder="little")[:, :n_inner].astype(np.int8)
        S = 2 * bits - 1
        E0 = K * np.sum(S[:, b0] * S[:, b1], axis=1).astype(np.float64)
        col1_idx = np.zeros(stop - start, dtype=np.int64)
        row1_idx = np.zeros(stop - start, dtype=np.int64)
        for k, b in enumerate(col1_bits):
            col1_idx += (S[:, b] > 0).astype(np.int64) << k
        for k, b in enumerate(row1_bits):
            row1_idx += (S[:, b] > 0).astype(np.int64) << k
        wgt = np.exp(E0)
        np.add.at(W, (col1_idx, row1_idx), wgt)

    ebits = np.unpackbits(
        np.arange(2 ** n_edge, dtype=np.uint64).view(np.uint8).reshape(2 ** n_edge, 8),
        axis=1, bitorder="little")[:, :n_edge].astype(np.int8)
    E = 2 * ebits - 1
    M = np.exp(K * (E @ E.T))
    return M @ W @ M.T


def analyze(L, K):
    A = build_ctm_effective_chunked(L, K)
    w = np.linalg.eigvalsh(A)
    lw = np.sort(np.log(np.clip(w, 1e-300, None)))[::-1]
    lw0 = lw - lw[0]
    vals = np.round(-lw0, 6)
    vals = vals[vals > 1e-9]
    # dedupe (numerical pairs)
    uniq = []
    for v in vals:
        if not uniq or abs(v - uniq[-1]) > 1e-4:
            uniq.append(float(v))
    uniq = np.array(uniq)
    # greedy subset-sum level extraction
    levels, seen = [], {0.0}
    for v in uniq:
        if any(abs(v - s) < 1e-5 for s in seen):
            continue
        levels.append(float(v))
        seen |= {s + float(v) for s in list(seen)}
    sums = {0.0}
    for wl in levels:
        sums |= {s + wl for s in list(sums)}
    resid = max(min(abs(v - s) for s in sums) for v in uniq)
    D = levels[0]
    rel = [wl / D for wl in levels]
    # deviation from equidistant (2j-1) Delta
    dev = max(abs(wl / D - (2 * j + 1)) for j, wl in enumerate(levels)) if D else np.nan
    return A.shape[0], levels, resid, dev, rel


def main():
    print("=" * 88)
    print("Ising CTM premise: A = tau * Gamma(e^{-u Delta_p});  log-eigenvalues =")
    print("subset sums of single-particle levels; equidistant in the limit (2j-1)D")
    print("=" * 88)
    for K in (0.5, 0.8):
        print(f"\n### K = {K} ###")
        print(f"{'L':>3} {'dim':>5} {'n_levels':>8} {'subset-sum resid':>17} "
              f"{'levels/D':>38} {'max |(w_j/D)-(2j-1)|':>22}")
        for L in (3, 4, 5, 6):
            dim, levels, resid, dev, rel = analyze(L, K)
            s = ",".join(f"{r:.3f}" for r in rel)
            print(f"{L:>3} {dim:>5} {len(levels):>8} {resid:>17.2e} {s:>38} {dev:>22.3f}")


if __name__ == "__main__":
    main()
