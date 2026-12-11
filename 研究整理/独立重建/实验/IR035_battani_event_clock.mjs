import {readFileSync} from 'node:fs';
const prior=JSON.parse(readFileSync("原始证据/GZ1056_巴塔尼逐度正斜升季节时三表闭合与原点反查留出实际输出_chatgpt.json","utf8"));
const w=x=>(x%360+360)%360,d=x=>w(x+180)-180,R=Math.PI/180,e=23+35/60,phi=21;
const tab=[0,...prior.rows.map(x=>x.a/60)];
function ra(l){l=w(l);let k=Math.floor(l);return tab[k]+(tab[k+1]-tab[k])*(l-k)}
function dec(l){return Math.asin(Math.sin(e*R)*Math.sin(l*R))/R}
function oa(l){return w(ra(l)-Math.asin(Math.tan(phi*R)*Math.tan(dec(l)*R))/R)}
function inv(f,x){let lo=0,hi=360;for(let i=0;i<55;i++){const m=(lo+hi)/2;if(f(m)<w(x))lo=m;else hi=m}return (lo+hi)/2}
const hm=(h,m)=>h*60+m;
const data=[
{id:1,kind:"lunar",date:"571-04-25",A:246,M:164,ta:hm(20,36),tm:hm(20,46),sb:hm(19,54),sm:hm(20,11),lambda:216+2/60},
{id:3,kind:"lunar",date:"590-10-18",A:85,M:344,ta:hm(21,19),tm:hm(21,20),sb:hm(20,37),sm:hm(20,48),lambda:27+6/60},
{id:4,kind:"lunar",date:"610-03-15",A:79,M:337,ta:hm(10,47),tm:hm(10,48),sb:hm(10,28),sm:hm(10,48),lambda:176+29/60},
{id:6,kind:"lunar",date:"622-02-01",A:221,M:132,ta:hm(23,46),tm:hm(23,46),sb:hm(24,5),sm:hm(24,17),lambda:135+28/60},
{id:8,kind:"lunar",date:"630-08-28",A:291+10/60,M:213+5/60,ta:hm(15,34),tm:hm(15,30),sb:hm(15,18),sm:hm(15,43),lambda:336+35/60},
{id:13,kind:"solar",date:"632-01-27",A:320,M:240+5/60,ta:hm(7,6),tm:hm(7,4),sb:hm(8,30),sm:hm(8,46),lambda:309+22/60}];
const rows=data.map(x=>{const sun=w(x.lambda+(x.kind==="lunar"?180:0)),thetaA=w(oa(x.A)-90),thetaM=ra(x.M),timeGap=x.ta-x.sb,shift=15*timeGap/60,thetaEvent=w(thetaA-shift),eventA=inv(oa,thetaEvent+90),eventM=inv(ra,thetaEvent),apparent=w(thetaA-ra(sun)+180)*4;return {...x,sun,thetaA,thetaM,thetaEvent,clockDiffA:x.ta-x.sb,clockDiffM:x.tm-x.sb,mumtahanGap:x.ta-x.sm,thetaGap:d(thetaA-thetaM),apparentProxyMinutes:apparent,apparentMinusPublished:apparent-x.ta,eventA,eventM,eventAError:d(eventA-x.A),eventMError:d(eventM-x.M)}});
const lunar=rows.filter(x=>x.kind==="lunar"),mm=x=>({min:Math.min(...x),max:Math.max(...x),minimax:(Math.max(...x)-Math.min(...x))/2,shift:(Math.max(...x)+Math.min(...x))/2});
const stats={battaniLunar:mm(lunar.map(x=>x.clockDiffA)),mumtahanLunar:mm(lunar.map(x=>x.mumtahanGap)),all:mm(rows.map(x=>x.clockDiffA)),trainShift:(rows[0].clockDiffA+rows[1].clockDiffA)/2,held:lunar.slice(2).map(x=>({id:x.id,error:x.clockDiffA-(rows[0].clockDiffA+rows[1].clockDiffA)/2}))};
const checks={tableShape:tab.length===361&&tab[360]===360,sourceClockSigns:lunar.some(x=>x.clockDiffA<0)&&lunar.some(x=>x.clockDiffA>0),singleShiftFails:stats.battaniLunar.minimax===30.5,tableInversion:rows.every(x=>Math.abs(d(oa(x.eventA)-x.thetaEvent-90))<1e-8&&Math.abs(d(ra(x.eventM)-x.thetaEvent))<1e-8),crossMidnight:rows[3].clockDiffA===-19,solarSeparate:rows[5].clockDiffA===-84,holdoutFails:stats.held.some(x=>Math.abs(x.error)>60)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));const result={scope:"published editor-inferred chart times vs two published zij syzygies (not independent observations); inherited native RA table and continuous declination/Mecca OA; fixed-angle time intervention 15deg/hour, not native absolute time production",data,rows,stats,checks};
console.log(JSON.stringify(result,null,2));
