import numpy as np

def fbm_cov(n, H):
    t = np.arange(1, n+1, dtype=float)
    s, u = np.meshgrid(t, t)

    return 0.5 * (s**(2*H) + u**(2*H) - np.abs(s - u)**(2*H))

def fbm_cholesky(n, H, rng):
    L = np.linalg.cholesky(fbm_cov(n, H))

    return np.concatenate([[0.0], L @ rng.standard_normal(n)])

def fbm_fast(n, H, rng):
    k = np.arange(n + 1, dtype=float)
    rho = 0.5 * ((k + 1)**(2*H) - 2 * k**(2*H) + np.abs(k - 1)**(2*H))
    row = np.concatenate([rho, rho[-2:0:-1]])
    lam = np.fft.fft(row).real

    # remove small rounding erros
    lam = np.maximum(lam, 0.0)
    m = len(row)
    z = rng.standard_normal(m) + 1j * rng.standard_normal(m)
    noise = np.fft.fft(np.sqrt(lam / m) * z).real[:n]

    return np.concatenate([[0.0], np.cumsum(noise)])