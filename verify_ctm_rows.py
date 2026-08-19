#!/usr/bin/env python3
"""
Efficient CTM construction via row transfer matrices.

A[a,b] = sum over interior rows s^1..s^{L-1} of
    exp( K [ sum_j V(s^j) + sum_j H(s^j,s^{j+1}) + <s^1,a> + sum_j s^j_1 b_j ] )
        = e(a)^T D_1(b_1) W D_2(b_2) W ... W D_{L-1}(b_{L-1}) 1

with  V(s)=sum_i s_i s_{i+1},  H(s,t)=sum_i s_i t_i,  W[s,t]=exp(K H(s,t)),
      D_j(b_j)=diag_s exp(K[V(s)+ s_1 b_j]),  e(a)_s = exp(K <s,a>).

Cost O(L 2^{3(L-1)}): reaches L = 8-9, where the approach to Baxter's
equidistant spectrum (alpha_r = (r-1) pi/2I, eq. 13.7.10) becomes visible.
"""
import numpy as np


def build_ctm_rows(L, K):
    n = L - 1                      # interior sites per row (cols 1..L-1)
    N = 2 ** n
    bits = np.unpackbits(
        np.arange(N, dtype=np.uint64).view(np.uint8).reshape(N, 8),
        axis=1, bitorder="little")[:, :n].astype(np.int8)
    S = 2 * bits - 1               # (N, n)
    V = np.sum(S[:, :-1] * S[:, 1:], axis=1).astype(np.float64) if n > 1 \
        else np.zeros(N)
    W = np.exp(K * (S @ S.T))
    Dplus = np.exp(K * (V + S[:, 0]))
    Dminus = np.exp(K * (V - S[:, 0]))
    E = np.exp(K * (S @ S.T))                      # (N, N): E[a, s] = e(a)_s
    A = np.zeros((N, N))
    for bm in range(N):          # left-edge config b (rows 1..L-1)
        # right-to-left vector chain: v = D_{L-1} 1; v = D_j W v
        v = np.ones(N)
        for j in range(L - 1, 0, -1):
            Dj = Dplus if (bm >> (j - 1)) & 1 else Dminus
            v = Dj * (W @ v)
        A[:, bm] = E @ v
    return A


def levels_report(L, K):
    A = build_ctm_rows(L, K)
    w = np.linalg.eigvalsh(A)
    w = np.clip(w, 1e-300, None)
    p = w / np.sum(w)
    lw = -np.log(p)                # CTM Hamiltonian eigenvalues (normalized)
    lw = np.sort(lw)
    # distinct values (pairs) and their ratios to the fundamental spacing
    uniq = []
    for x in lw:
        if not uniq or abs(x - uniq[-1]) > 1e-6 * max(1.0, abs(x)):
            uniq.append(float(x))
    uniq = np.array(uniq)
    D = uniq[1] - uniq[0] if len(uniq) > 1 else 1.0
    ratios = (uniq[: min(8, len(uniq))] - uniq[0]) / D
    return uniq, D, ratios


def main():
    print("=" * 88)
    print("Efficient CTM (row transfer matrices): approach to Baxter's")
    print("equidistant spectrum  alpha_r = (r-1) Delta  (eq. 13.7.10)")
    print("=" * 88)
    for K in (0.5, 0.8):
        print(f"\n### K = {K} ###")
        print(f"{'L':>3} {'dim':>5} {'Delta':>9} "
              f"{'levels/D (first 8, should -> 0,1,2,3,4,5,6,7)':>50}")
        for L in (5, 6, 7, 8, 9, 10, 11):
            uniq, D, ratios = levels_report(L, K)
            s = ",".join(f"{r:.3f}" for r in ratios)
            print(f"{L:>3} {uniq.size:>5} {D:>9.4f} {s:>50}")


if __name__ == "__main__":
    main()
