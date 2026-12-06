import {readFileSync} from 'node:fs';
function experiment(old8,old9){
const r=Math.PI/180,S=3600/r,e=.0169,b=.999857185,mod=(x,m)=>((x%m)+m)%m,wrap=x=>mod(x+180,360)-180;
function solar(m){let M=m*r,shape=wrap(Math.atan2(Math.sin(M)/b,Math.cos(M))/r-m)*r,c=2*Math.atan2(e*Math.sin(M),1-e*Math.cos(M))+shape;let t=M+c;const dist=T=>{let a=2+2*e*Math.cos(T),z=2*e*Math.sin(T);return 2-(a+z*z/a)/2},cubic=d=>((1+e)**3-d**3)*1e4;return {m,C:c*S,trueArgument:t/r,meanDistance:dist(M),trueDistance:dist(t),meanAsTrue:cubic(dist(M)),trueCubic:cubic(dist(t))}}
const cubeMax=((1+e)**3-(1-e)**3)*1e4,ex=solar(36);
let cubeGrid={count:0,maxDiff:0,witness:null,maxSecondDiff:0,maxSecondMeanDiff:0};
for(let j=0;j<36000;j++){let z=solar(j/100),tab=solar(Math.round(j/100)).meanAsTrue,delta=Math.round(tab)-z.trueCubic,exact=z.trueCubic/cubeMax;if(Math.abs(delta)>cubeGrid.maxDiff){cubeGrid.maxDiff=Math.abs(delta);cubeGrid.witness={...z,tab:Math.round(tab),delta}}cubeGrid.maxSecondDiff=Math.max(cubeGrid.maxSecondDiff,Math.abs(237*(Math.round(tab)/1014-exact)));cubeGrid.maxSecondMeanDiff=Math.max(cubeGrid.maxSecondMeanDiff,Math.abs(22*(Math.round(tab)/1014-exact)));cubeGrid.count++}
const second=(1994+237*923/1014)*Math.sin(2*349.5*r),third=145*Math.sin(92.4*r),last=-(159+(139-159)*.3)*Math.sin(349*r);
const imin=(4*3600+59*60+35)/3600,imax=imin+1065/3600;
function incl(A,D){let v=1-Math.cos(2*A*r),w=1-Math.cos(2*D*r);return (imax*3600-532.5*v+40.75*v*w)/3600}
function proj(u,i){let a=u*r,bb=i*r,l=Math.atan2(Math.cos(bb)*Math.sin(a),Math.cos(a))/r;return {lon:wrap(l-u)*3600,lat:Math.asin(Math.sin(bb)*Math.sin(a))*S,relativeLon:mod(l,360)}}
const A=242+46/60,D=349+16/60,u=230+51/60,tableI=imin+228/3600,ic=incl(A,D);
const table={inclAdd:223+Math.round(129*6/163),lon:-(384+Math.round(47*228/1065)),lat:-(13929+Math.round(33/10)+Math.round(824*228/1065))};
const continuous=proj(u,tableI),continuousFull=proj(u,ic);
const maxProj=Math.asin((1-Math.cos(imax*r))/(1+Math.cos(imax*r)))*S;
let grid={count:0,maxLon:0,maxLat:0,maxInverseError:0,maxInterpolationLon:0,maxInterpolationLat:0,witness:null};
for(let a=0;a<3600;a++){let u=a/10,lo=proj(u,imin),hi=proj(u,imax);for(let i=0;i<=100;i++){let f=i/100,inc=imin+(imax-imin)*f,p=proj(u,inc),l=lo.lon+(hi.lon-lo.lon)*f,lat=lo.lat+(hi.lat-lo.lat)*f;grid.maxInterpolationLon=Math.max(grid.maxInterpolationLon,Math.abs(l-p.lon));grid.maxInterpolationLat=Math.max(grid.maxInterpolationLat,Math.abs(lat-p.lat));if(Math.abs(p.lon)>grid.maxLon){grid.maxLon=Math.abs(p.lon);grid.witness={u,inc,...p}}grid.maxLat=Math.max(grid.maxLat,Math.abs(p.lat));let inv=Math.atan2(Math.sin(p.relativeLon*r)/Math.cos(inc*r),Math.cos(p.relativeLon*r))/r;grid.maxInverseError=Math.max(grid.maxInverseError,Math.abs(wrap(inv-u)));grid.count++}}
const v=12/86400;function F(t){let u=45+v*(t+300);return v*(t+300)+proj(u,imax).lon/3600}
let lo=-300,hi=1500;for(let k=0;k<60;k++){let mid=(lo+hi)/2;if(F(mid)<0)lo=mid;else hi=mid}const root=(lo+hi)/2;
const checks=[Math.round(ex.meanAsTrue)===923,Math.round(ex.trueCubic)!==923,Math.round(cubeMax)===1014,Math.round(cubeMax*100)===101410,Math.round(second)===old8.second,Math.round(third)===145,Math.round(last)===29,table.inclAdd===228,table.lon===-394,table.lat===-14108,Math.abs(ic*3600-imin*3600-228)<1,Math.abs(continuous.lon-table.lon)<1,Math.abs(continuous.lat-table.lat)<2,grid.maxLon<=maxProj+1e-8,grid.maxInverseError<1e-8,root>0&&F(-300)<0,old9.tableInitial===-old8.initial];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,table,ex,cubeMax,second,third,last,continuous,ic,root}));return {ex,cubeMax,cubeGrid,second,third,last,table,ic,continuous,continuousFull,maxProj,grid,synthetic:{rateDegDay:12,whiteRoot:-300,eclipticRoot:root,delta:root+300,rootResidual:F(root),analyticBoundAt12DegDay:maxProj*2},checks}
}
const old=["原始证据/GZ808_后编月离三年根与一平均异读及初均插值顺序实际输出_chatgpt.json","原始证据/GZ809_后编月离最高双输出及二次切线初均几何实际输出_chatgpt.json"].map(p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8')));console.log(JSON.stringify(experiment(...old),null,2));
