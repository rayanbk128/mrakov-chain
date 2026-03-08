import numpy as np
import fractions
def chain_markov(pi0,p,n):
    pn=pi0 @ np.linalg.matrix_power(p, n)
    return pn

A = np.array([[0.6, 0.4, 0.0],
                  [0.8, 0.0, 0.2],
                  [0.5, 0.0, 0.5]])



b=np.array([[1/3, 0.0, 0.0,1/3,1/3],
                  [0.0, 1/6, 1/6,1/2,1/6],
                  [0.0, 1/6, 1/6,1/2,1/6],
                  [0.0, 0.0, 0.0,1,0.0],
                  [0.0, 0.0, 0.0,0.0,1]])
N=(900)
P0=np.array([1, 0, 0, 0, 0])
pi_n=(chain_markov(P0,b,N))
#pi_n=np.round(pi_n,2)
print (b)
print(f"Distribution after {N} steps: {pi_n}")

"""while True:
    if p==0:
     break"""
"""def r_stasionner(p):
    n=1
    x=1000000
    P0=np.array([1, 0, 0, 0, 0])
    for n in x:
        if (np.allclose(chain_markov(P0,p,n),chain_markov(P0,p,n+1))):
            b=n
            break    
    return chain_markov(P0,p,b)

vv=r_stasionner(b)
print(f"station: {vv}")  """