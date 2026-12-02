// Executed V8 in GZ491; run node. Manual same-edition provisional data.
const rad=Math.PI/180,R=49+41/60,e=10+19/60,r=5+15/60;
const q=x=>{let a=x*rad,d=Math.sqrt(R*R-e*e*Math.sin(a)**2)+e*Math.cos(a);return Math.asin(r/d)/rad};
const geom=x=>60*(q(x)-q(0))/(q(180)-q(0)),ratio=(x,k=11/9)=>{let c=Math.cos(x*rad);return 60*(1-c)/(1-c+k*(1+c))},cosine=x=>30*(1-Math.cos(x*rad));
const knots=[3+24/60,4+32/60,6+25/60,8+18/60,10+22/60,12+26/60];
const greek=x=>{let z=(x-30)/6,j=Math.floor(z);return j===5?knots[j]:knots[j]+(z-j)*(knots[j+1]-knots[j])};
const obs=[3,4,4,4,4,5,5,5,5,6,6,6,7,7,7];let points=obs.map((w,i)=>[30+i,w]).slice(1);
let scores=[ratio,geom,cosine,greek].map(f=>({match:points.filter(([x,w])=>Math.round(f(x))===w).length,mae:points.reduce((a,[x,w])=>a+Math.abs(f(x)-w),0)/points.length,miss:points.filter(([x,w])=>Math.round(f(x))!==w).map(([x,w])=>[x,w,Math.round(f(x))])}));console.log(scores);
const anchors=[[30,3],[60,13],[90,27],[120,43],[150,55]];let lo=0,hi=Infinity,bl,bh;for(let [x,w] of anchors.concat(points)){let c=Math.cos(x*rad),p=1-c,s=1+c,l=p/s*(60/(w+.5)-1),h=p/s*(60/(w-.5)-1);if(l>lo){lo=l;bl=[x,w]}if(h<hi){hi=h;bh=[x,w]}}console.log({lo,hi,bl,bh,compatible:lo<=hi});
console.log({q0:q(0),q180:q(180),q120:q(120),anchors:[0,30,60,90,120,150,180].map(x=>[x,geom(x),ratio(x)])});
const A=[[30,139,70],[60,248,123],[90,299,155],[120,272,152],[150,163,95],[174,35,21]];
const k=A[0][2]/A[0][1];console.log({rows:A.map(([m,g,r])=>({m,g,r,ratio:r/g,residual:r-k*g})),det:A[0][1]*A[4][2]-A[4][1]*A[0][2],fit:k});
// Actual V8: match 13,10,2,11 of 14; MAE .2547459503,.3167772707,.9011203888,.2853174603.
// ratio miss X42 obs7 predict6 (6.4554); all anchor+holdout k interval approx 1.1818181818..1.2128169939. DO NOT refit as validation.
// q0=5.0198001317 q180=7.6638873875 q120=6.8976382459 deg.
// determinant=1795 arcmin²; residual at 150=12.9136691 arcmin; Greek table only, not Chinese table determinant.