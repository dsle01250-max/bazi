import {readFileSync} from 'node:fs';
function audit(old,cn,base){
const orb=Object.fromEntries(old.names.map((n,i)=>[n,old.ar[i]])), wrap=x=>((x+180)%360+360)%360-180;
// original Maṇau Mercury Virgo 10, Jupiter Pisces 17, Mars Gemini 11 or 9.
// fixed illustrative direct speeds, only relative ordering matters; local linear times not historical ephemeris.
const cases=[9,11,1,19].map(deg=>{let M=160,J=347,A=60+deg,vM=1.2,vJ=.1,vA=.5;let ePair=wrap(J-M-180),eBlock=wrap(M-A-90),tPair=ePair/(vM-vJ),tBlock=-eBlock/(vM-vA);
return{marsDegree:deg,mercury:M,jupiter:J,mars:A,ePair,eBlock,tPair,tBlock,baseApplication:ePair>0&&ePair<=(orb["水"]+orb["木"])/2,manau:Math.abs(eBlock)<=orb["火"],futureFirst:tBlock>0&&tBlock<tPair};});
const position=old.cases[0].pos, oldSpeedCases=old.cases.slice(0,2).map(r=>({pos:r.pos,vel:r.vel,transfer:r.transfer,collection:r.collection}));
const native=cn.gates.map(g=>({kind:g.kind,target:g.target,without:g.without,with:g.with}));
const chains=[{name:"恩星受制",targetRole:1,blocked:true,rescued:false},{name:"恩星复能",targetRole:1,blocked:true,rescued:true},{name:"难星受制",targetRole:-1,blocked:true,rescued:false},{name:"难星复能",targetRole:-1,blocked:true,rescued:true}].map(r=>({...r,activeBefore:!r.blocked,activeAfter:!r.blocked||r.rescued,effectBefore:r.blocked?0:r.targetRole,effectAfter:!r.blocked||r.rescued?r.targetRole:0}));
// Two isolated chains from text, not a universal fixpoint law.
const nested=[false,true].map(secondRescue=>({secondRescue,firstRescuerInitiallyBlocked:true,firstRescuerActive:secondRescue,originalRescueAvailable:secondRescue}));
const rescue=base.rescue.find(r=>r.victim==="土");
const checks={priorSamePosition:oldSpeedCases.every(r=>r.pos.join()===position.join())&&oldSpeedCases[0].transfer!==oldSpeedCases[1].transfer,baseApplication:cases.every(r=>r.baseApplication),originalTwo:cases.slice(0,2).every(r=>r.manau),futureOnlyFails:cases[0].futureFirst===false&&cases[1].futureFirst===true,outerOrb:cases.slice(2).every(r=>!r.manau),oppositeRecovery:chains[1].effectAfter===1&&chains[3].effectAfter===-1,disabledBoth:chains[0].effectAfter===0&&chains[2].effectAfter===0,nestedGate:nested[0].originalRescueAvailable===false&&nested[1].originalRescueAvailable===true,cnRescue:rescue.child==="金"&&rescue.attacker==="木",priorLocalGates:native.length===3&&native[0].with===false&&native[1].with===false&&native[2].with===true};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,cases}));return{scope:"native examples and explicitly conditional local abstractions; original degrees for two maṇau examples, illustrative velocities and outer-orb controls not historical chart; no complete Chinese Boolean rule or astrological efficacy; prior Arabic/Indian event examples reused",orb,cases,oldSpeedCases,native,chains,nested,rescue,checks};}
const sources=[{"path":"原始证据/GZ1018_乾元七曜光度与阿拉伯Tajika移聚光及相遇反射轴实际输出_chatgpt.json","blob":"060902f9ea4e1f45bf7368dacce3383bbc359ca3"},{"path":"原始证据/GZ1203_七政三身宫下游宫主碰撞与宫度四主分层实际输出_chatgpt.json","blob":"726c9ffe7283430796d195facab2ffd2e07d87ba"},{"path":"原始证据/GZ1199_五星固定身份关系图与时令外部状态反证实际输出_chatgpt.json","blob":"3db946acf15497080b4466079c92f4cb597c7142"}];
console.log(JSON.stringify({sources,...audit(...sources.map((r,i)=>JSON.parse(readFileSync(process.argv[i+2]||r.path,'utf8'))))},null,2));
