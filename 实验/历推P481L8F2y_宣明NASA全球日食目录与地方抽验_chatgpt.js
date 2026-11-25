// P481L8F2y. node this.js frozen-F2x.js. Eclipse Predictions by Fred Espenak (NASA's GSFC); Eclipse Predictions by Fred Espenak, www.EclipseWise.com. Executed V8; CLI NOT_RUN.
function audit(events,dates){
 const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
 const rows=dates.split("\n").flatMap(l=>{const [y,...ds]=l.split(" ");return ds.map(d=>({date:y+"-"+d.slice(0,2)+"-"+d.slice(2),jdn:jdn(+y,+d.slice(0,2),+d.slice(2))}));});
 if(rows.length!==156)throw Error("NASA count "+rows.length);
 const match=rows.map((v,i)=>{const e=events.reduce((a,b)=>Math.abs(a.jdn-v.jdn)<=Math.abs(b.jdn-v.jdn)?a:b);return {...v,id:6725+i,k:e.k,err:e.jdn-v.jdn,near:e.near,strict:e.strict,x:e.c.x,side:e.c.side};});
 const actual=new Set(match.map(e=>e.k));const tally=fn=>{let a={tp:0,fp:0,fn:0,tn:0};for(let e of events){let p=fn(e),g=actual.has(e.k);a[g?(p?"tp":"fn"):(p?"fp":"tn")]++;}return a;};
 const main="anchor/-1/peak/all";
 const datasets=[
 {date:"866-06-16",source:"EclipseWise DE406",dt:2421.6,t0:11,tan:.0045966,coef:[[.13311,-.01952,23.5770,.53587,-.01024,345.3216],[.567,.06275,.0003,.00009,.00008,14.9992],[0,-.00016,0,-.00001,-.00001,0],[-.00001,0,0,0,0,0]]},
 {date:"885-06-16",source:"NASA cached second-order coefficients; cubic omitted",dt:2287.8,t0:11,tan:.0045964,coef:[[-.048487,.630394,23.5771809,.530030,-.016027,345.285309],[.5811951,.0620427,.000196,-.0000086,-.0000085,14.999260],[.0000221,-.0002059,-.000005,-.0000128,-.0000127,0]]},
 {date:"875-06-07",source:"NASA cached second-order coefficients; cubic omitted",dt:2359.7,t0:11,tan:.0046,coef:[[.148007,1.3197941,23.1826706,.532984,-.013088,345.7854],[.5773809,-.0097834,.0031,.0000636,.0000633,14.99951],[-.0000202,-.0002391,-.000005,-.0000125,-.0000124,0]]}
 ];
 function local(e,lat,lon,delta){const rad=Math.PI/180,phi=lat*rad,u=Math.atan(.99664719*Math.tan(phi)),rc=Math.cos(u),rs=.99664719*Math.sin(u);
 let best={gap:Infinity},visible=0,first=null,last=null,bestVisible={gap:Infinity};
 for(let i=-10800;i<=10800;i+=1){let t=i/3600;
 const [x,y,d,l1,l2,mu]=Array.from({length:6},(_,j)=>e.coef.reduce((a,r,k)=>a+r[j]*t**k,0));
 const dd=d*rad,H=(mu+lon-15.04107*(e.dt+delta)/3600)*rad;
 const xi=rc*Math.sin(H),eta=rs*Math.cos(dd)-rc*Math.sin(dd)*Math.cos(H),zeta=rs*Math.sin(dd)+rc*Math.cos(dd)*Math.cos(H);
 const rho=Math.hypot(x-xi,y-eta),gap=rho-(l1-zeta*e.tan),alt=Math.asin(Math.sin(phi)*Math.sin(dd)+Math.cos(phi)*Math.cos(dd)*Math.cos(H))/rad;
 const sample={t,alt,gap,localMeanHour:e.t0+t-(e.dt+delta)/3600+lon/15};if(gap<best.gap)best=sample;if(alt>=0&&gap<bestVisible.gap)bestVisible=sample;
 if(alt>=0&&gap<=0){visible++;if(!first)first=sample;last=sample;}
 }return {delta,lat,lon,best,bestVisible,visibleSeconds:visible,first,last};}
 const locals=datasets.map(e=>({date:e.date,source:e.source,cases:[-120,0,120].map(d=>local(e,34+23/60+52/3600,113+8/60+44/3600,d))}));
 const result={n:rows.length,unique:actual.size,errHist:match.reduce((a,e)=>(a[e.err]=(a[e.err]||0)+1,a),{}),max:Math.max(...match.map(e=>Math.abs(e.err))),near:tally(e=>e.near),strict:tally(e=>e.strict),positive:tally(e=>e.branches[main].M>0),onset:tally(e=>e.branches[main].onset),miss:match.filter(e=>!e.near),extra:events.filter(e=>e.near&&!actual.has(e.k)).map(e=>({k:e.k,jdn:e.jdn,x:e.c.x})),samples:match.filter(e=>["87446469","87446704","87446580"].includes(e.k)),match,locals};
 if(result.unique!==156||result.near.tp!==151||result.near.fp!==0||result.max!==1)throw Error("F2y regression");return result;
}
const dates="822 0425 1018\n823 0414 1008\n824 0403 0926\n825 0221 0817\n826 0210 0807\n827 0131 0727\n828 0120 0616 0715 1210\n829 0605 1130\n830 0525 1119\n831 0515 1108\n832 0404 0927\n833 0325 0917\n834 0314 0907\n835 0303 0827\n836 0122 0717\n837 0110 0706 1231\n838 0625 1220\n839 0516 0615 1110\n840 0505 1029\n841 0425 1018\n842 0414 1007\n843 0305 0829\n844 0222 0817\n845 0210 0807\n846 0131 0727 1222\n847 0616 1211\n848 0605 1129\n849 0525 1118\n850 0416 0515 1009\n851 0405 0928\n852 0324 0917\n853 0313 0907\n854 0201 0728\n855 0122 0717\n856 0111 0706 1231\n857 0527 0625 1120\n858 0516 1109\n859 0506 1029\n860 0424 1018\n861 0315 0908\n862 0304 0829\n863 0221 0818\n864 0211 0806\n865 0101 0626 1222\n866 0616 1211\n867 0606 1130\n868 0426 0525 1019\n869 0415 1009\n870 0404 0928\n871 0324 0918\n872 0212 0808\n873 0201 0728\n874 0122 0717\n875 0111 0607 0706 1201\n876 0527 1119\n877 0516 1109\n878 0506 1029\n879 0326 0919\n880 0314 0908\n881 0304 0828\n882 0221 0817\n883 0112 0708\n884 0102 0626 1221\n885 0616 1210\n886 0507 0606 1030\n887 0427 1020\n888 0415 1009\n889 0404 0928\n890 0223 0819\n891 0212 0808\n892 0202 0727";
const source=require('fs').readFileSync(process.argv[2],'utf8');
const result=new Function(source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);/,"return run();"))();
console.log(JSON.stringify(audit(result.X.events,dates),null,2));
