import numpy as np

def partitioned_inverse(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    H_inv = np.linalg.inv(H)
    MH_inv = np.linalg.inv(E - F @ H_inv @ G)

    return np.block([[MH_inv, -MH_inv @ F @ H_inv], [-H_inv @ G @ MH_inv, H_inv @ G @ MH_inv @ F @ H_inv + H_inv]])

def block_slogdet(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    MH = E - F @ np.linalg.solve(H, G)
    sign_MH, log_MH = np.linalg.slogdet(MH)
    sign_H, log_H = np.linalg.slogdet(H)

    return sign_MH * sign_H, log_MH + log_H

def bordered_inverse(A_inv, b, c):
    b = np.reshape(b, (-1, 1))
    s = c - (b.T @ A_inv @ b).item()

    if(abs(s) < 1e-12):
        raise ValueError
    
    return np.block([[A_inv + A_inv @ b @ b.T @ A_inv / s, - A_inv @ b / s], [-b.T @ A_inv / s, np.array([[1 / s]])]])
