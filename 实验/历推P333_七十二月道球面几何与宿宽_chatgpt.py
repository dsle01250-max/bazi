# P333 sphere geometry proxy, not Wang Pu's original tables
import numpy as np
C=365.25;eps=23.6;inc=6*360/C
d=np.arange(72)*5;u=np.arange(720)*.5
def wrap(x):return (x+180)%360-180
def geom(d,u,i=inc):
    D,U,I,E=np.deg2rad(d),np.deg2rad(u),np.deg2rad(i),np.deg2rad(eps)
    x=np.cos(D)*np.cos(U)-np.sin(D)*np.cos(I)*np.sin(U)
    y=np.sin(D)*np.cos(U)+np.cos(D)*np.cos(I)*np.sin(U)
    z=-np.sin(I)*np.sin(U)
    lam=np.rad2deg(np.arctan2(y,x))%360;beta=np.rad2deg(np.arcsin(z))
    yy=y*np.cos(E)-z*np.sin(E)
    ra=np.rad2deg(np.arctan2(yy,x))%360
    proj=np.rad2deg(np.arctan2(yy/np.cos(E),x))%360
    return lam,beta,ra,proj
lam,beta,ra,proj=geom(d[:,None],u[None,:])
I=np.rad2deg(np.arccos(np.cos(np.deg2rad(eps))*np.cos(np.deg2rad(inc))+np.sin(np.deg2rad(eps))*np.sin(np.deg2rad(inc))*np.cos(np.deg2rad(d))))
print("incl",inc,I[::9],len(np.unique(np.round(I,10))))
for name,err in [('arc-lon',wrap(lam-(d[:,None]+u))),('projection-lon',wrap(proj-lam)),('RA-lon',wrap(ra-lam))]:
    print(name,abs(err).mean(),abs(err).max())
def at_lon(D,lam):
    b=np.arctan(-np.tan(np.deg2rad(inc))*np.sin(np.deg2rad(lam-D)))
    L=np.deg2rad(lam);E=np.deg2rad(eps)
    ra=np.rad2deg(np.arctan2(np.cos(b)*np.sin(L)*np.cos(E)-np.sin(b)*np.sin(E),np.cos(b)*np.cos(L)))%360
    return np.rad2deg(b),ra
D=np.arange(0,360,.5)[:,None];L=np.arange(360)[None,:]
b,r=at_lon(D,L)
for name,dd in [('floor',np.floor(D/5)*5),('mid',np.floor(D/5)*5+2.5),('nearest',np.floor((D+2.5)/5)*5)]:
    b2,r2=at_lon(dd,L)
    print(name,abs(b2-b).mean(),abs(b2-b).max(),abs(wrap(r2-r)).mean(),abs(wrap(r2-r)).max())
w=np.array([26,8,12,10.25,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11])
bound=(270+(np.r_[0,w.cumsum()]-9.3045)*360/C)%360
def inv_arc(D,ra,i=inc):
    D,R,E,i=np.deg2rad(D),np.deg2rad(ra),np.deg2rad(eps),np.deg2rad(i)
    X1=np.cos(D);Y1=np.sin(D)*np.cos(E);X2=-np.sin(D)*np.cos(i);Y2=np.cos(D)*np.cos(i)*np.cos(E)+np.sin(i)*np.sin(E)
    c=Y2*np.cos(R)-X2*np.sin(R);s=-Y1*np.cos(R)+X1*np.sin(R)
    return np.rad2deg(np.arctan2(s,c))%360
ww=(np.diff(inv_arc(d[:,None],bound[None,:]),axis=1)%360)*C/360
ew=(np.diff(inv_arc(d[:,None],bound[None,:],0),axis=1)%360)*C/360
assert ww.shape==(72,28) and np.allclose(ww.sum(1),C)
idx=np.unravel_index(abs(ww-ew).argmax(),ww.shape)
print("closure",ww.sum(1).min(),ww.sum(1).max(),"delta",abs(ww-ew).mean(),abs(ww-ew).max(),idx,d[idx[0]],ww[idx],ew[idx],w[idx[1]])
