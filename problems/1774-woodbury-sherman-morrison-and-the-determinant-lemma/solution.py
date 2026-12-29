import numpy as np

def woodbury_solve(sigma_diag, X, B):
    inv = (1.0 / sigma_diag)[:, None]
    B2 = B[:, None] if B.ndim == 1 else B

    return (inv * B2 - (inv * X) @ np.linalg.solve(np.eye(X.shape[1]) + X.T @ (inv * X), X.T @ (inv * B2))).reshape(B.shape)

def sherman_morrison(A_inv, u, v):
    u = np.reshape(u, (-1, 1))
    v = np.reshape(v, (-1, 1))
    s = 1 + (v.T @ (A_inv @ u)).item()
    if(s == 0):
        raise ValueError
    
    return A_inv - (A_inv @ u) @ (v.T @ A_inv) / s

def logdet_rank_one_update(logdet_A, A_inv, u, v):
    u = np.reshape(u, (-1, 1))
    v = np.reshape(v, (-1, 1))
    s = 1 + (v.T @ A_inv @ u).item()

    if(s <= 0):
        raise ValueError
    
    return logdet_A + np.log(s)
