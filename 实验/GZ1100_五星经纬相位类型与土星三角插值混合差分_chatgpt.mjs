const input={
  "source": "Yano 1999 I Appendix 2 p314 electronic table; first 4 northern rows only, signed branch unambiguous; image access failed",
  "centrumScaled": [
    50,
    53,
    56,
    59
  ],
  "anomalyScaled": [
    0,
    10,
    20,
    30,
    40,
    50,
    60,
    70,
    80,
    90,
    100,
    110,
    120
  ],
  "latitudeArcmin": [
    [
      124,
      127,
      132,
      142,
      152,
      162,
      167,
      165,
      156,
      145,
      135,
      129,
      124
    ],
    [
      120,
      123,
      128,
      137,
      148,
      158,
      161,
      160,
      150,
      139,
      130,
      125,
      120
    ],
    [
      105,
      108,
      112,
      121,
      130,
      139,
      142,
      141,
      132,
      122,
      114,
      110,
      105
    ],
    [
      83,
      85,
      89,
      95,
      103,
      109,
      111,
      109,
      103,
      95,
      89,
      85,
      83
    ]
  ],
  "variants": [
    {
      "row": 0,
      "col": 3,
      "v": 141,
      "edition": "CQ"
    },
    {
      "row": 1,
      "col": 8,
      "v": 123,
      "edition": "H"
    }
  ],
  "apogeeDailyArcsec": 0.1643067444266767
};
function run(x){const tests=[],assert=(v,s)=>{if(!v)throw Error(s);tests.push(s)},wrap=x=>((x%360)+360)%360,circ=x=>wrap(x+180)-180;
 const grid=(table)=>{let cells=[],max=0,sum=0,n=0,nonzero=0;for(let i=0;i<table.length-1;i++)for(let j=0;j<table[i].length-1;j++){const a=table[i][j],b=table[i+1][j],c=table[i][j+1],d=table[i+1][j+1],mix=d-b-c+a;cells.push({i,j,x:x.centrumScaled[i],y:x.anomalyScaled[j],a,b,c,d,mix,centerError:mix/4});for(let q=0;q<10;q++)for(let r=0;r<10;r++){let u=q/10,v=r/10,add=a+u*(b-a)+v*(c-a),bi=(1-u)*(1-v)*a+u*(1-v)*b+(1-u)*v*c+u*v*d,e=bi-add;assertLocal(e-u*v*mix);max=Math.max(max,Math.abs(e));sum+=e*e;n++;if(Math.abs(e)>1e-10)nonzero++;}}return {cells,n,nonzero,rms:Math.sqrt(sum/n),max,maxMixed:Math.max(...cells.map(c=>Math.abs(c.mix))),mixedNonzero:cells.filter(c=>c.mix!==0).length};};
 function assertLocal(e){if(Math.abs(e)>1e-9)throw Error("mixed term identity")}
 const source=grid(x.latitudeArcmin), variants=x.variants.map(v=>{const t=x.latitudeArcmin.map(r=>[...r]);t[v.row][v.col]=v.v;const z=grid(t);return {variant:v,maxMixed:z.maxMixed,gridMax:z.max,rms:z.rms};});
 const examples=[false,true].map(inner=>{const L=240,alpha=75,A=90,gamma=wrap(L-(inner?0:alpha)-A),eps=7;return {inner,L,alpha,A,gamma,longitudePhase:[wrap(alpha+eps),wrap(gamma-eps)],latitudeRaw:[alpha/3,gamma/6],latitudeIfWrongCorrected:[wrap(alpha+eps)/3,wrap(gamma-eps)/6],conservation:circ(wrap(alpha+eps)+wrap(gamma-eps)-alpha-gamma)};});
 const station=[1,5,10,30].map(days=>({days,omittedHArcsec:days*x.apogeeDailyArcsec}));assert(x.latitudeArcmin.length===4&&x.latitudeArcmin.every(r=>r.length===13),"52 secondhand north table values");assert(source.cells.length===36&&source.n===3600,"36 cells and 3600 interior incl edges");assert(source.mixedNonzero>0,"not all cells separable");assert(source.max>0,"full bilinear not equivalent to 3-corner method");assert(examples.every(e=>Math.abs(e.conservation)<1e-10),"phase sign convention conserved (reuse identity diagnostic, no new grid)");assert(examples.every(e=>Math.abs(e.latitudeIfWrongCorrected[0]-e.latitudeRaw[0]-7/3)<1e-10&&Math.abs(e.latitudeIfWrongCorrected[1]-e.latitudeRaw[1]+7/6)<1e-10),"same term name different typed latitude address");assert(station[2].omittedHArcsec>1.6&&station[2].omittedHArcsec<1.7,"conditional ten-day omitted apogee phase");return {input:x,source,variants,examples,station,tests};}
console.log(JSON.stringify(run(input),null,2));
