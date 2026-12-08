function run(){
const m=x=>(x%12+12)%12, B="子丑寅卯辰巳午未申酉戌亥",el=["水","土","木","木","土","火","火","土","金","金","土","水"];
const twelve=[["J","H"],["B","Y"],["Y","B"],["B","D"],["S","H"],["J","D"],["J","Y"],["Y","J"],["J","N"],["J","A"],["Y","N"],["Y","A"]];
const ten=[["J","H"],["J","Y"],["Y","B"],["B","D"],["S","H"],["J","D"],["J","Y"],["Y","J"],["J","N"],["Y","A"]];
const C=(v,edges)=>edges.map(([a,b])=>m(v[a]-v[b]));
const recover=c=>{let J=0,H=m(-c[0]),Y=m(-c[1]),B=m(Y-c[2]),D=m(-c[5]),S=m(c[4]+H),N=m(-c[8]),A=m(Y-c[9]);return {J,H,Y,B,D,S,N,A}};
const expand=c=>{let v=recover(c);return C(v,twelve)};
const constraints=c=>[m(c[1]-c[6]),m(c[1]+c[7]),m(c[5]-c[6]-c[2]-c[3])];
let witnesses=0,eq2=0,eq10=0,both=0;
for(let Y=0;Y<12;Y++)for(let B=0;B<12;B++)for(let A=0;A<12;A++){let v={J:0,H:3,Y,B,D:7,S:6,N:9,A},c=C(v,ten),t=C(v,twelve);if(constraints(c).some(x=>x!==0)||Object.keys(v).some(k=>v[k]!==recover(c)[k])||expand(c).join()!==t.join())throw Error("graph");witnesses++;if(c[1]===t[1])eq2++;if(c[9]===t[9])eq10++;if(c[1]===t[1]&&c[9]===t[9])both++;}
const rankBasis=[1,2,3,5,6,9,10]; // 1-based independent edges
const migrate=[];for(let b=0;b<12;b++)for(let a=0;a<12;a++){let M=m(2+a-b),D=m(2+a-M),fixed=m(2+a-b),reverseMonth=m(1-M),Dref=m(2+a-reverseMonth);migrate.push({b,a,M,D,fixed,Dref});}
const jan=migrate.filter(x=>x.b===2),inverse=Array.from({length:12},(_,a)=>{let ground=m(10-4+a),forward=m(10+4-a);return {a,ground,forward,element:el[ground],forwardElement:el[forward]}});
const tests=[new Set(ten.map(e=>e.join())).size===9,witnesses===1728,eq2===144&&eq10===144&&both===12,rankBasis.length===7,migrate.every(r=>r.D===r.b),new Set(migrate.map(r=>r.D)).size===12,jan.every(r=>r.M===r.a&&r.D===2),migrate.filter(r=>r.fixed===r.D).length===144/12,migrate.filter(r=>r.Dref===r.D).length===0,inverse.every(r=>m(r.ground-r.a)===6),inverse.filter(r=>r.ground===r.forward).length===2];
if(!tests.every(Boolean))throw Error(JSON.stringify(tests));return {scope:"formal branch-address hypotheses; native p224 example lacks age value and actual date; no calendar ephemeris or historical outcome",ten,twelve,graph:{vertices:8,rank:7,edges:10,distinctEdges:9,independentCycles:3,rankBasis,witnesses,eq2,eq10,both},migrate,jan,inverse,forwardColorMatches:inverse.filter(r=>r.element===r.forwardElement).length,tests};
}
console.log(JSON.stringify(run(),null,2));
