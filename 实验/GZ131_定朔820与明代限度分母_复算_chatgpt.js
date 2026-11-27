// GZ131 actually executed V8 core. Candidate of Li/Zhang 1996; not recovered original table.
const A=365.2425,B=29.530593,T=27.5546,mod=(x,n)=>(x%n+n)%n;
const ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8,p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=g=>.11081575-.0005815*g-.00000975*g*(g-1);
function solar(t){t=mod(t,A);let h=A/2;return t<=88.909225?ps(t):t<h?ns(h-t):t<=h+93.712025?-ns(t-h):-ps(A-t)}
function lunar(u){u=mod(u,T);let h=T/2;return u<6.888?-p(u/.082):u<h?-p((h-u)/.082):u<h+6.888?p((u-h)/.082):p((T-u)/.082)}
function v(u){u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)}
function row(N,k,R=20.205,U=13.0205){let mid=N*(A-Math.floor(N/100)*.0001),r=mod(mid+R,B),t=-r+k*B,u=mod(mid+U+t,T),g=mod(mid+55.06+t,60),s=solar(t),m=lunar(u),w=v(u),d1=.082*(s+m)/w,d2=.082*(s+m)/(w-.082);return {N,k,t:mod(t,A),u,g,s,m,w,d1,d2,out1:mod(g+d1,60),out2:mod(g+d2,60),local:2188925.56+mid+t}}
const ref=[14.7167,44.4806,14.1337,43.674,13.104,42.4538,11.7483,41.0289,10.3509,39.7568,9.27,38.9055,8.6609,38.5079,8.3393,38.0399,7.6204,37.0913,6.4612,35.7601,5.0248,34.3301,3.7031,33.1704,2.7553,32.4645,2.2772,32.1052];
const r=ref.map((x,i)=>({...row(19,i),ref:x}));console.log(JSON.stringify(r,null,2));
console.log(JSON.stringify(Array.from({length:14},(_,i)=>row(0,i,20.185,13.1904)),null,2));
