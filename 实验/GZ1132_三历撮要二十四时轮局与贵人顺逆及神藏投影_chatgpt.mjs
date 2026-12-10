function experiment(){
const labels="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬".split("");
const el="水水土土木木木木土木火火火火土土金金金金土金水水".split("");
const de="土火火木土木土金土水金水".split("");
const mod=(x,n)=>((x%n)+n)%n, ceil=p=>mod(Math.ceil(p/2),12),floor=p=>Math.floor(p/2),D24=p=>mod(p-21,24)<12?1:-1,D12=p=>mod(p-11,12)<6?1:-1;
const control={木:"土",土:"水",水:"火",火:"金",金:"木"};
const idx=[1,2,4,6,7,9], names=["腾蛇","朱雀","勾陈","天空","白虎","玄武"],expected=["壬","癸","甲","巽","丙","坤"];
const eval24=(h,j,a)=>{let p=mod(h+2*(a-j),24),d=D24(p);return {p,d,rows:idx.map((k,i)=>{let q=mod(p+2*d*k,24);return {name:names[i],q,at:labels[q],element:el[q],hidden:control[el[q]]===de[k],p12:ceil(q),at12:labels[2*ceil(q)],hidden12:control[el[2*ceil(q)]]===de[k]}})}};
const aggregate=anchors=>{let count=0,dirCeil=0,dirFloor=0,placements=0,loss=0,scoreChange=0,all24=0,all12=0,full12Lost=0,by={},hist={},fullAnchors={};for(let h=0;h<24;h++)for(let j=0;j<12;j++)for(let a of anchors){const x=eval24(h,j,a),p12=mod(ceil(h)+a-j,12),df=D12(mod(floor(h)+a-j,12));count++;dirCeil+=x.d===D12(p12);dirFloor+=x.d===df;let s=0,t=0;for(let i=0;i<idx.length;i++){let z=x.rows[i];placements+=z.p12===mod(p12+D12(p12)*idx[i],12);loss+=z.hidden!==z.hidden12;s+=z.hidden;t+=z.hidden12}scoreChange+=s!==t;all24+=s===6;all12+=t===6;full12Lost+=s===6&&t!==6;if(s===6)fullAnchors[labels[x.p]]=(fullAnchors[labels[x.p]]??0)+1;let k=h%2;by[k]??={n:0,scoreChange:0,loss:0};by[k].n++;by[k].scoreChange+=s!==t;by[k].loss+=x.rows.filter(z=>z.hidden!==z.hidden12).length;hist[`${s}->${t}`]=(hist[`${s}->${t}`]??0)+1;}return{count,dirCeil,dirFloor,placements,loss,scoreChange,all24,all12,full12Lost,by,hist,fullAnchors}};
const all=aggregate(Array.from({length:12},(_,i)=>i)),legal=aggregate([1,7,0,8,11,9,11,9,1,7,0,8,1,7,6,2,5,3,5,3]),ex=eval24(3,10,7);
return {labels,el,example:ex,expected,all,legal,checks:{exampleAnchor:labels[ex.p]==="乾",exampleDirection:ex.d===1,example6:ex.rows.every((z,i)=>z.at===expected[i]&&z.hidden),projected3:ex.rows.filter(z=>z.hidden12).length===3,allDirections:all.dirCeil===all.count,floorFails:all.dirFloor<all.count,placement:all.placements===all.count*6,evenLoss:all.by[0].loss===0,oddLoss:all.by[1].loss>0,legalSize:legal.count===5760,legalNoFull12:legal.all12===0&&legal.full12Lost===legal.all24}};
}
console.log(JSON.stringify(experiment(),null,2));
