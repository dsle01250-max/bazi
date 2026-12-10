import {readFileSync} from 'node:fs';
function compare(x,old,modern){
const N=164387n,D=9464n,A=N*3456675n,w=A/D,wr=A%D,m=N*8361n/676n,md=m*384075n/13006n,mr=m*384075n%13006n,j=old.winterJdn+Number(w-BigInt(old.winterDay)),t=x.target-j-Number(wr)/9464,q=15+2068.125/9464,Y=3456675/9464,C=6913691/18928;
const P=[3775023n,7381223n,3578246n,5526200n,1096683n],mean=P.map((p,i)=>({name:["木","火","土","金","水"][i],next:Number(p-A%p)/9464,period:Number(p)/9464,prev:Number(-A%p)/9464}));
const jm=mean[0].prev,jc=jm+(4080-67*Math.floor(jm+Y-15*q))/676,ja=t-jc,jmove=(171*ja-ja*(ja-1)/2)/676;
const vm=mean[3].prev,vc=vm-3,va=t-vc,v_move=-5+27+(va-59)*207/170;
const sc=mean[2].next-9,sa=t-sc;
const rm=mean[4].prev,rc=rm+1,ra=t-rc,re=rm+mean[4].period-52;
const wrap=v=>(v+540)%360-180;
const obs=modern.rows[1].data;
const wuyin=[{name:"木",t:jc,age:ja,stage:"first direct",relative:-14-ja+jmove},{name:"土",t:sc,age:sa,stage:"first direct",relative:-17-sa+sa*60/676},{name:"金",t:vc,age:va,stage:"morning fast",relative:-11-va+v_move},{name:"水",t:rc,age:ra,stage:"hidden candidate",nextEvening:re,relative:null},{name:"火",stage:"UNKNOWN",relative:null}].map(r=>{let i=modern.names.indexOf(r.name);return {...r,scaled:r.relative===null?null:r.relative*360/C,modernRA:obs[i][5],residual:r.relative===null?null:wrap(r.relative*360/C-obs[i][5])}});
const l=x.prior[0],L=489428/1340;
const linde=[["月",l.moon],["土",l.saturn],["木",x.rows.find(r=>r.name==="木").phase]].map(([name,v])=>{let d=wrap((v-l.sun)*360/L),o=obs[modern.names.indexOf(name)][4];return {name,scaled:d,modernLon:o,residual:wrap(d-o)}});
const checks={N:N===164387n,anchor:j===1963936,anchorGanzhi:(j+49)%60===Number(w%60n),target:x.target===1963955,woodFirst:ja>0&&ja<114,earthFirst:sa>0&&sa<83,venusFast:va>59&&va<229,waterHidden:ra>40&&t<re,allModernFlags:modern.flag===260&&modern.eqflag===2308,moonLinde:Math.abs(linde[0].residual)<5,woodLindeCounterexample:Math.abs(linde[2].residual)>140,woodWuyin:Math.abs(wuyin[0].residual)<5};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,wuyin,linde}));
return {scope:"same Julian date, LMT conditional, apparent geocentric RA vs Wuyin scaled equatorial phase and ecliptic longitude vs Linde scaled ecliptic phase; not physical elongation comparison; independent modern computation, no fitting; historical approximations retained",N:String(N),A:String(A),winterDay:String(w),wr:String(wr),m:String(m),meanMoonDay:String(md),mr:String(mr),winterJdn:j,targetT:t,mean,wuyin,linde,checks};
}
const read=p=>JSON.parse(readFileSync(p,'utf8'));
console.log(JSON.stringify(compare(read("原始证据/GZ1191_麟德665共同历日锚及木火金水前周期阶段实际输出_chatgpt.json"),read("原始证据/GZ1182_戊寅657辰星晨夕平见定见及初见连续宿度复装实际输出_chatgpt.json"),read("原始证据/GZ1192_665同日Moshier外验及戊寅麟德木星反证_现代实际输出_chatgpt.json")),null,2));
