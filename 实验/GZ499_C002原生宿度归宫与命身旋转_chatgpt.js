// Actual V8 runs in GZ499; node reproducible. No solar anchor, no fit.
const order=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],idx=n=>order.indexOf(n);
const p=[["日","斗",3,"丑"],["月","柳",3,"未"],["水","斗",2,"寅"],["金","尾",5,"寅"],["火","尾",0,"卯"],["木","井",26,"未"],["土","胃",3,"酉"],["炁","奎",6,"戌"],["孛","轸",2,"巳"],["罗","氐",9,"卯"],["计","胃",12,"酉"],["命","柳",5,"午"]];
const yu=[["危",12.6491,"亥"],["奎",1.7363,"戌"],["胃",3.7456,"酉"],["毕",6.8805,"申"],["井",8.3494,"未"],["柳",3.868,"午"],["张",15.2606,"巳"],["轸",10.0797,"辰"],["氐",1.1452,"卯"],["尾",3.0115,"寅"],["斗",3.7685,"丑"],["女",2.0638,"子"]];
const alt=yu.map(x=>x[0]=="斗"?["斗",2.7685,"丑"]:x);
const xue=[["危",12,"亥"],["奎",1,"戌"],["胃",3,"酉"],["毕",6,"申"],["井",8,"未"],["柳",3,"午"],["张",14,"巳"],["轸",9,"辰"],["氐",1,"卯"],["尾",3,"寅"],["斗",3,"丑"],["女",1,"子"]];
const ming=[["箕",4+17/60,"丑"],["牛",1+6/60,"子"],["危",1+47/60,"亥"],["室",11+40/60,"戌"],["娄",1+14/60,"酉"],["昴",5+13/60,"申"],["觜",11+25/60,"未"],["井",29+52/60,"午"],["星",7+51/60,"巳"],["翼",11+24/60,"辰"],["亢",46/60,"卯"],["房",2+12/60,"寅"]];
function check(b,scale=1,inclusive=true,tol=0){const a=b.slice().sort((a,b)=>idx(a[0])-idx(b[0])||a[1]-b[1]);const cl=(n,d)=>a.filter(x=>idx(x[0])<idx(n)||x[0]==n&&(inclusive?x[1]<=d:x[1]<d)).at(-1)?.[2]??a.at(-1)[2];const rows=p.map(([id,n,d,w])=>{const q=cl(n,d*scale);let opts=[...new Set([cl(n,(d-tol)*scale),q,cl(n,(d+tol)*scale)])];return {id,q,w,opts}});return {exact:rows.filter(x=>x.q==x.w).length,possible:rows.filter(x=>x.opts.includes(x.w)).length,miss:rows.filter(x=>x.q!=x.w).map(x=>x.id),rows}}
console.log({yuan:check(yu,1,true,.5),alt:check(alt,1,true,.5),xue:check(xue,1,true,.5),xueStrict:check(xue,1,false,.5),ming:check(ming,360/365.25,true,.5)})
const widths=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.005,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];let start={},sum=0;order.forEach((n,i)=>{start[n]=sum;sum+=widths[i]});
for(const bs of [yu,alt]){let a=bs.map(([n,d,p])=>[p,start[n]+d]).sort((a,b)=>a[1]-b[1]);let arc=a.map(([p,x],i)=>[p,(a[(i+1)%12][1]-x+sum)%sum]);console.log({sum,douLiu:start["柳"]-start["斗"],arc,range:Math.max(...arc.map(x=>x[1]))-Math.min(...arc.map(x=>x[1]))})}
const b=[..."子丑寅卯辰巳午未申酉戌亥"],mod=x=>(x%12+12)%12,i=x=>b.indexOf(x),sun=i("丑"),moon=i("未"),h=i("戌"),m=mod(sun+3-h),body=mod(moon+9-h);
const target=[..."午巳辰卯寅丑子亥戌酉申未"];console.log({m:b[m],body:b[body],moonDirect:b[moon],reverse:b[mod(sun-3+h)],match:target.filter((v,j)=>b[mod(m-j)]===v).length,opposite:target.filter((v,j)=>b[mod(m+j)]===v).length});
let c={N:0,same:0,bodyDirect:0,both:0,identity:0};for(let s=0;s<12;s++)for(let l=0;l<12;l++)for(let h=0;h<12;h++){let m=mod(s+3-h),b=mod(l+9-h);c.N++;c.same+=m==b;c.bodyDirect+=b==l;c.both+=m==b&&b==l;c.identity+=mod(b-m)==mod(l-s+6)}console.log(c);
// actual outputs: Yuan3.7685 10/12, Yuan2.7685 11/12, Xue inclusive11/12 strict10/12 both possible12/12, Ming8/12.
// dou→liu211.195 ancient deg, total365.255, ranges4.4021/5.4021. C002 命午/身午 direct未, reverse申; people12/12 vs2/12.
// grid1728, same144, direct144, both12, identity1728. Abstract combos not historical birth population.
console.log([["year",365.241696,365.2425],["syn",29.530590,29.530593965603195],["anom",27.554600,27.554584446349647],["drac",27.212220,27.21222298323535]].map(([n,a,b])=>[n,(a-b)*86400]));
