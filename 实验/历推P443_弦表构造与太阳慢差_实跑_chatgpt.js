// P443: executable V8/Node, identical experiment function executed twice in tool. No external dependencies.
function experiment(){
const rad=Math.PI/180,sex=(a,b=0,c=0)=>a+b/60+c/3600, exact=a=>120*Math.sin(a*rad/2), q=(x,n)=>Math.round(x*60**n)/60**n, cos=c=>Math.sqrt(Math.max(0,1-(c/120)**2)), add=(a,b)=>a*cos(b)+b*cos(a), sub=(a,b)=>a*cos(b)-b*cos(a), half=c=>c/Math.sqrt(2+2*cos(c)),supp=c=>Math.sqrt(Math.max(0,14400-c*c));
const ref=[[.5,0,31,25],[1,1,2,50],[1.5,1,34,15],[2,2,5,40],[2.5,2,37,4],[3,3,8,28],[3.5,3,39,52],[4,4,11,16],[4.5,4,42,40],[5,5,14,4],[5.5,5,45,27],[6,6,16,49],[6.5,6,48,11],[7,7,19,33],[7.5,7,50,54],[29.5,30,33,8],[30,31,3,30],[30.5,31,33,50],[36,37,4,55],[60,60,0,0],[72,70,32,3],[90,84,51,10],[120,103,55,23],[180,120,0,0]].map(([a,...v])=>[a,sex(...v)]);
const indian=[0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3177,3256,3321,3372,3409,3431,3438];
const mae=v=>v.reduce((a,b)=>a+Math.abs(b),0)/v.length;
const seed={36:30*(Math.sqrt(5)-1),60:60,72:Math.sqrt(9000-1800*Math.sqrt(5))};
seed[12]=sub(seed[72],seed[60]);for(let a=6;a>=.75;a/=2)seed[a]=half(seed[2*a]);const bounds=[2*seed[1.5]/3,4*seed[.75]/3];if(!(bounds[0]<exact(1)&&exact(1)<bounds[1]))throw Error("bounds");
function build(n,mode){
 const r=x=>n===null?x:q(x,n);
 const c12=r(sub(r(seed[72]),60));let c15=r(half(r(half(r(half(c12))))));let c075=r(half(c15));
 const c1=mode==="printed"?sex(1,2,50):r((2*c15/3+4*c075/3)/2),c05=r(half(c1));
 const t=Array(361).fill(NaN);t[0]=0;t[3]=c15;
 for(let k=6;k<=180;k+=3)t[k]=r(add(t[k-3],c15));
 for(let k=0;k<180;k+=3){t[k+1]=r(add(t[k],c05));t[k+2]=r(sub(t[k+3],c05))}
 for(let k=181;k<=360;k++)t[k]=r(supp(t[360-k]));
 if(t.some(x=>!Number.isFinite(x)))throw Error("invalid table");
 return t
}
const models=[["unrounded_bound",build(null,"bound")],["2_places_printed",build(2,"printed")],["3_places_bound",build(3,"bound")],["5_places_bound",build(5,"bound")],["direct_round_control",Array.from({length:361},(_,i)=>q(exact(i/2),2))],["unrounded_printed",build(null,"printed")],["2_places_bound",build(2,"bound")],["3_places_printed",build(3,"printed")],["5_places_printed",build(5,"printed")]];
const rows=models.map(([name,t])=>{const err=t.slice(1).map((v,i)=>(v-exact((i+1)/2))*3600);const rounded=t.map(v=>q(v,2));const re=ref.map(([a,v])=>Math.round((rounded[a*2]-v)*3600));const iv=indian.map((v,i)=>Math.round(3438*t[15*i]/120)-v);return {name,mae_length_seconds:mae(err),max_length_seconds:Math.max(...err.map(Math.abs)),ref_exact:re.filter(x=>x===0).length,ref_within_one:re.filter(x=>Math.abs(x)<=1).length,ref_mae:mae(re),india_exact:iv.filter(x=>x===0).length,india_max:Math.max(...iv.map(Math.abs)),india_diff:iv,monotone:t.every((v,i)=>i===0||v>=t[i-1])}});
const tr=ref.filter(([a])=>a<=7.5);function inverse(c){for(let i=1;i<tr.length;i++)if(c<=tr[i][1])return tr[i-1][0]+(c-tr[i-1][1])*(tr[i][0]-tr[i-1][0])/(tr[i][1]-tr[i-1][1]);throw Error("outside reference")}
const solar=[1,-1].map(sign=>{let transverse=sex(1,15),along=60+sign*sex(2,10),hyp=q(Math.hypot(transverse,along),1),norm=120*transverse/hyp,rounded=q(norm,1),printed=sign===1?sex(2,25):sex(2,34);return {side:sign===1?"apogee+30":"perigee-30",transverse,along,hyp,norm,rounded,printed,computed_arc:inverse(rounded),printed_arc:inverse(printed),computed_half_arc_min:inverse(rounded)*30,printed_half_arc_min:inverse(printed)*30,exact_half_arc_min:Math.atan2(2.5*Math.sin(30*rad),60+sign*2.5*Math.cos(30*rad))/rad*60}});
const tab=models[4][1],grid=Array.from({length:10801},(_,i)=>i/60);const interpolation=grid.map(a=>{const k=Math.min(359,Math.floor(a*2)),f=a*2-k;return (tab[k]*(1-f)+tab[k+1]*f-exact(a))*3600});
const india=indian.map((v,i)=>({angle:i*3.75,original:v,greek_scaled:Math.round(3438*models[0][1][15*i]/120),exact_rounded:Math.round(3438*Math.sin(i*3.75*rad))}));
return {seed,bounds,exact1:exact(1),historical1:sex(1,2,50),sample_n:ref.length,rows,solar,interpolation:{n:grid.length,mae:mae(interpolation),max:Math.max(...interpolation.map(Math.abs))},india,reference:ref,table:models.map(([name,t])=>({name,values:t}))}
}
console.log(JSON.stringify(experiment(),null,2));
