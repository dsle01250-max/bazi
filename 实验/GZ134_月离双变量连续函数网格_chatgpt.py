import numpy as np
D,A=np.meshgrid(np.arange(360.),np.arange(360.),indexing='ij')
s=lambda x:np.sin(np.deg2rad(x))
c=lambda x:np.cos(np.deg2rad(x))
deg=np.rad2deg
e=10+19/60; R=49+41/60; r=5+15/60
rho=np.sqrt(R**2-(e*s(2*D))**2)+e*c(2*D)
shift=deg(np.arctan2(e*s(2*D),rho+e*c(2*D)))
def ep(a,rho):return -deg(np.arctan2(r*s(a),rho+r*c(a)))
w=(deg(np.arcsin(r/rho))-deg(np.arcsin(r/60)))/(deg(np.arcsin(r/(R-e)))-deg(np.arcsin(r/60)))
P=ep(A+shift,60)+w*(ep(A+shift,R-e)-ep(A+shift,60))
dP=P-ep(A,60)
I=-(2+29/60)*s(D)*c(A-D)
modern=-2.548*s(D)*c(A-D)
for name,v in [('P',dP),('I',I),('modern',modern)]:
 print(name,np.max(abs(v)),np.sqrt(np.mean((v-modern)**2)),[round(float(np.sqrt(np.mean(v[k]**2))),5) for k in [0,45,90,135,180]])
print('P-I',np.sqrt(np.mean((dP-I)**2)),np.max(abs(dP-I)))
print('P shift',shift[45,0],'P sample',[(a,round(dP[45,a],5),round(I[45,a],5),round(modern[45,a],5)) for a in [0,90,180,270]])
