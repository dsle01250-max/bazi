# GZ306 general 5x5 positive distinct integer magic square sum73 feasibility proxy
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
K=30; N=25*K
lines=[list(range(i*5,i*5+5)) for i in range(5)]+[list(range(i,25,5)) for i in range(5)]+[list(range(0,25,6)),list(range(4,21,4))]
A=lil_matrix((25+K+12,N)); lo=np.r_[np.ones(25),np.zeros(K),np.full(12,73)]; hi=np.r_[np.ones(25),np.ones(K),np.full(12,73)]
for i in range(25): A[i,i*K:(i+1)*K]=1
for j in range(K): A[25+j,j::K]=1
for k,line in enumerate(lines):
 for i in line: A[25+K+k,i*K:(i+1)*K]=np.arange(1,K+1)
res=milp(np.zeros(N), integrality=np.ones(N), bounds=Bounds(0,1),constraints=LinearConstraint(A.tocsr(),lo,hi),options={'time_limit':8})
print(res.message)
if res.x is not None:
 a=np.rint(res.x).reshape(25,K)@np.arange(1,K+1)
 print(a.reshape(5,5),len(set(a)),[sum(a[i] for i in l) for l in lines])
