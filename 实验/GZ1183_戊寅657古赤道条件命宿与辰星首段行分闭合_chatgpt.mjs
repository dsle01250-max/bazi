import {readFileSync} from 'node:fs';
function calc(x){
const D=18928n,C=6913691n,step=1285n*28n;
const table=[["虚",10],["危",17],["室",16],["壁",9],["奎",16],["娄",12],["胃",14],["昴",11],["毕",16],["觜",2],["参",9],["井",33],["鬼",4],["柳",15],["星",7],["张",18],["翼",18],["轸",17],["角",12],["亢",9],["氐",15],["房",5],["心",5],["尾",18],["箕",11],["斗",26],["牛",8],["女",12]];
const total=table.reduce((s,r)=>s+r[1],0);
function label(v,offset=6,alt=false){let z=(v+BigInt(offset)*D)%C;for(let [name,d] of table){if(alt&&name==="毕")d=17;if(alt&&name==="觜")d=1;if(alt&&name==="参")d=10;if(alt&&name==="鬼")d=3;let width=BigInt(d)*D+(name==="斗"?4971n:0n);if(z<width)return {name,degree:Number(z/D),rem:String(z%D),continuous:Number(z)/Number(D),floor26:Number(z%D/728n),nearest26:Number((z%D+364n)/728n),internalFloor:Number(z%D/28n),internalNearest:Number((z%D+14n)/28n)};z-=width;}throw Error("label");}
const a=BigInt(x.initial2),s=BigInt(x.solar2);
const rows=Array.from({length:11},(_,k)=>{const v=(a+BigInt(k)*step)%C;return {k,jdn:x.eventJdn+k,phase2:String(v),phase:Number(v)/Number(D),han:label(v),hanOffset5:label(v,5),dayanIntegerComparator:label(v,6,true),sunPhase:Number((s+BigInt(k)*D)%C)/Number(D)}});
const checks={circumference:BigInt(total)*D+4971n===C,tenDay:10n*1285n===19n*676n+6n,initialGap:(a-s+C)%C===17n*D,allDaily:rows.slice(1).every((r,i)=>BigInt(r.phase2)-BigInt(rows[i].phase2)===step),firstMansion:rows[0].han.name==="井",lastMansion:rows[10].han.name==="井",preservePhase:rows[0].phase===x.initialPhase,slowFour:4*169===676};if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"conditional Han integer mansion widths plus Wuyin Dou fraction; day offsets from initial event, not midnight positions; Dayan integer comparator only, not Dayan native chart",table,total,rows,checks,visibleDurationCandidate:30+7/676,meanEveningToMorning:52,remainingPhaseCandidate:52-(30+7/676),solar:label(s)};
}
console.log(JSON.stringify(calc(JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1182_戊寅657辰星晨夕平见定见及初见连续宿度复装实际输出_chatgpt.json",'utf8'))),null,2));
