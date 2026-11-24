// P328 reproducible V8/Node experiment, NOT original Qintian tables
const rows=[
  {
    "year": 960,
    "label": "1",
    "J": 2071728,
    "s": 44.98146111111111,
    "l": 5.102806944444445,
    "intervalGeo": [
      -18.1767,
      5.8381
    ]
  },
  {
    "year": 960,
    "label": "2",
    "J": 2071758,
    "s": 74.51205555555556,
    "l": 7.078805555555555,
    "intervalGeo": [
      -6.4116,
      17.6064
    ]
  },
  {
    "year": 960,
    "label": "3",
    "J": 2071787,
    "s": 104.04265,
    "l": 9.054804166666667,
    "intervalGeo": [
      -18.6184,
      5.3997
    ]
  },
  {
    "year": 960,
    "label": "4",
    "J": 2071817,
    "s": 133.57324444444444,
    "l": 11.030802777777778,
    "intervalGeo": [
      -6.8373,
      17.1783
    ]
  },
  {
    "year": 960,
    "label": "5",
    "J": 2071846,
    "s": 163.1038388888889,
    "l": 13.006801388888888,
    "intervalGeo": [
      -19.21,
      4.7981
    ]
  },
  {
    "year": 960,
    "label": "6",
    "J": 2071876,
    "s": 192.63443333333333,
    "l": 14.9828,
    "intervalGeo": [
      -7.8747,
      16.1211
    ]
  },
  {
    "year": 960,
    "label": "7",
    "J": 2071906,
    "s": 222.1650277777778,
    "l": 16.95879861111111,
    "intervalGeo": [
      3.1106,
      27.0968
    ]
  },
  {
    "year": 960,
    "label": "8",
    "J": 2071935,
    "s": 251.69562222222223,
    "l": 18.934797222222223,
    "intervalGeo": [
      -10.0888,
      13.8935
    ]
  },
  {
    "year": 960,
    "label": "9",
    "J": 2071965,
    "s": 281.2262166666667,
    "l": 20.910795833333335,
    "intervalGeo": [
      0.6336,
      24.6154
    ]
  },
  {
    "year": 960,
    "label": "10",
    "J": 2071994,
    "s": 310.7568111111111,
    "l": 22.886794444444444,
    "intervalGeo": [
      -12.6099,
      11.3737
    ]
  },
  {
    "year": 960,
    "label": "11",
    "J": 2072024,
    "s": 340.28740555555555,
    "l": 24.862793055555557,
    "intervalGeo": [
      -1.7538,
      22.2365
    ]
  },
  {
    "year": 960,
    "label": "12",
    "J": 2072053,
    "s": 4.5735,
    "l": 26.838791666666665,
    "intervalGeo": [
      -14.6154,
      9.3864
    ]
  },
  {
    "year": 961,
    "label": "1",
    "J": 2072083,
    "s": 34.10409444444444,
    "l": 1.2601944444444444,
    "intervalGeo": [
      -3.127,
      20.8855
    ]
  },
  {
    "year": 961,
    "label": "2",
    "J": 2072112,
    "s": 63.63468888888889,
    "l": 3.2361930555555554,
    "intervalGeo": [
      -15.4205,
      8.5968
    ]
  },
  {
    "year": 961,
    "label": "3",
    "J": 2072142,
    "s": 93.16528333333333,
    "l": 5.212191666666667,
    "intervalGeo": [
      -3.6162,
      20.402
    ]
  },
  {
    "year": 961,
    "label": "闰3",
    "J": 2072171,
    "s": 122.69587777777778,
    "l": 7.188190277777778,
    "intervalGeo": [
      -15.8326,
      8.1844
    ]
  },
  {
    "year": 961,
    "label": "4",
    "J": 2072200,
    "s": 152.2264722222222,
    "l": 9.164188888888889,
    "intervalGeo": [
      -28.1355,
      -4.1238
    ]
  },
  {
    "year": 961,
    "label": "5",
    "J": 2072230,
    "s": 181.75706666666667,
    "l": 11.1401875,
    "intervalGeo": [
      -16.6679,
      7.3327
    ]
  },
  {
    "year": 961,
    "label": "6",
    "J": 2072260,
    "s": 211.2876611111111,
    "l": 13.11618611111111,
    "intervalGeo": [
      -5.5619,
      18.4272
    ]
  },
  {
    "year": 961,
    "label": "7",
    "J": 2072289,
    "s": 240.81825555555557,
    "l": 15.092184722222223,
    "intervalGeo": [
      -18.7071,
      5.2762
    ]
  },
  {
    "year": 961,
    "label": "8",
    "J": 2072319,
    "s": 270.34885,
    "l": 17.068183333333334,
    "intervalGeo": [
      -7.9722,
      16.0095
    ]
  },
  {
    "year": 961,
    "label": "9",
    "J": 2072349,
    "s": 299.87944444444446,
    "l": 19.044181944444443,
    "intervalGeo": [
      2.7524,
      26.735
    ]
  },
  {
    "year": 961,
    "label": "10",
    "J": 2072378,
    "s": 329.4100388888889,
    "l": 21.020180555555555,
    "intervalGeo": [
      -10.4351,
      13.5519
    ]
  },
  {
    "year": 961,
    "label": "11",
    "J": 2072408,
    "s": 358.9406333333334,
    "l": 22.996179166666668,
    "intervalGeo": [
      0.5793,
      24.5768
    ]
  },
  {
    "year": 961,
    "label": "12",
    "J": 2072437,
    "s": 23.22672777777778,
    "l": 24.972177777777777,
    "intervalGeo": [
      -12.0591,
      11.95
    ]
  },
  {
    "year": 962,
    "label": "1",
    "J": 2072467,
    "s": 52.75732222222222,
    "l": 26.94817638888889,
    "intervalGeo": [
      -0.4023,
      23.6138
    ]
  },
  {
    "year": 962,
    "label": "2",
    "J": 2072496,
    "s": 82.28791666666666,
    "l": 1.3695791666666666,
    "intervalGeo": [
      -12.6327,
      11.3855
    ]
  },
  {
    "year": 962,
    "label": "3",
    "J": 2072525,
    "s": 111.8185111111111,
    "l": 3.3455777777777778,
    "intervalGeo": [
      -24.84,
      -0.8222
    ]
  },
  {
    "year": 962,
    "label": "4",
    "J": 2072555,
    "s": 141.34910555555555,
    "l": 5.3215763888888885,
    "intervalGeo": [
      -13.0813,
      10.9329
    ]
  },
  {
    "year": 962,
    "label": "5",
    "J": 2072584,
    "s": 170.8797,
    "l": 7.297575,
    "intervalGeo": [
      -25.5147,
      -1.5094
    ]
  },
  {
    "year": 962,
    "label": "6",
    "J": 2072614,
    "s": 200.41029444444445,
    "l": 9.273573611111111,
    "intervalGeo": [
      -14.2726,
      9.7203
    ]
  },
  {
    "year": 962,
    "label": "7",
    "J": 2072643,
    "s": 229.9408888888889,
    "l": 11.249572222222222,
    "intervalGeo": [
      -27.3398,
      -3.3549
    ]
  },
  {
    "year": 962,
    "label": "8",
    "J": 2072673,
    "s": 259.47148333333337,
    "l": 13.225570833333334,
    "intervalGeo": [
      -16.5793,
      7.4027
    ]
  },
  {
    "year": 962,
    "label": "9",
    "J": 2072703,
    "s": 289.0020777777778,
    "l": 15.201569444444445,
    "intervalGeo": [
      -5.8593,
      18.1227
    ]
  },
  {
    "year": 962,
    "label": "10",
    "J": 2072732,
    "s": 318.53267222222223,
    "l": 17.177568055555554,
    "intervalGeo": [
      -19.086,
      4.8988
    ]
  },
  {
    "year": 962,
    "label": "11",
    "J": 2072762,
    "s": 348.06326666666666,
    "l": 19.153566666666666,
    "intervalGeo": [
      -8.175,
      15.8179
    ]
  },
  {
    "year": 962,
    "label": "12",
    "J": 2072792,
    "s": 12.349361111111111,
    "l": 21.12956527777778,
    "intervalGeo": [
      3.0568,
      27.0622
    ]
  }
];
const events=[
  [
    "S",
    956,
    2,
    14,
    12.85194
  ],
  [
    "S",
    956,
    8,
    9,
    -8.60443
  ],
  [
    "S",
    957,
    2,
    2,
    5.64835
  ],
  [
    "S",
    957,
    7,
    29,
    -0.35409
  ],
  [
    "S",
    958,
    1,
    22,
    -3.46762
  ],
  [
    "S",
    958,
    6,
    19,
    9.28178
  ],
  [
    "S",
    958,
    7,
    19,
    6.46428
  ],
  [
    "S",
    958,
    12,
    13,
    -8.3202
  ],
  [
    "S",
    959,
    6,
    9,
    6.83759
  ],
  [
    "S",
    959,
    12,
    3,
    -2.70904
  ],
  [
    "S",
    960,
    5,
    28,
    -0.93658
  ],
  [
    "S",
    960,
    11,
    21,
    4.19497
  ],
  [
    "S",
    961,
    5,
    17,
    -7.04275
  ],
  [
    "S",
    961,
    11,
    11,
    7.70917
  ],
  [
    "S",
    962,
    4,
    7,
    -2.68269
  ],
  [
    "S",
    962,
    5,
    6,
    -6.30079
  ],
  [
    "S",
    962,
    10,
    1,
    -1.19973
  ],
  [
    "L",
    956,
    2,
    28,
    -4.85903
  ],
  [
    "L",
    956,
    8,
    24,
    3.63747
  ],
  [
    "L",
    957,
    1,
    18,
    2.92124
  ],
  [
    "L",
    957,
    7,
    14,
    -7.33073
  ],
  [
    "L",
    958,
    1,
    8,
    9.36511
  ],
  [
    "L",
    958,
    7,
    3,
    -11.27827
  ],
  [
    "L",
    958,
    12,
    28,
    11.02059
  ],
  [
    "L",
    959,
    6,
    23,
    -7.97423
  ],
  [
    "L",
    959,
    12,
    18,
    5.32546
  ],
  [
    "L",
    960,
    5,
    13,
    5.60526
  ],
  [
    "L",
    960,
    6,
    12,
    -0.04664
  ],
  [
    "L",
    960,
    11,
    6,
    -10.35583
  ],
  [
    "L",
    961,
    5,
    3,
    11.88905
  ],
  [
    "L",
    961,
    10,
    26,
    -12.43361
  ],
  [
    "L",
    962,
    4,
    22,
    11.88333
  ],
  [
    "L",
    962,
    10,
    16,
    -7.8024
  ]
];
const F=13500,Lc=371986.97/F,Lq=19839309/720000,Yq=262976040/720000,Mq=21262028/720000;
const tp=[0,1319,2469,3447,4246,4863,5294,5480,5195,4724,4074,3234,2217,1032,-293,-1577,-2687,-3628,-4385,-4963,-5349,-5429,-5105,-4589,-3892,-3013,-1960,-737];
const ap=[0,-131,-245,-342,-421,-482,-525,-543,-515,-468,-403,-320,-219,-102,29,156,266,360,435,492,530,538,506,455,386,299,195,74];
function nodes(vals,split,L){const a=vals.map((v,i)=>[i,v]);a.push([6+split[0],vals[6]+(vals===tp?213:-21)],[13+split[1],0],[20+split[2],vals[20]+(vals===tp?-160:16)],[L,0]);return a.sort((a,b)=>a[0]-b[0]);}
const tn=nodes(tp,[11996.75/F,10493.5/F,8990.25/F],Lc),an=nodes(ap,[.88875,.7775,.66625],27.555),sn=[0,782,1395,1857,2185,2385,2452,2385,2185,1857,1395,782,0].map((v,i)=>[i,v]);
function interp(a,x){for(let i=1;i<a.length;i++)if(x<=a[i][0])return a[i-1][1]+(a[i][1]-a[i-1][1])*(x-a[i-1][0])/(a[i][0]-a[i-1][0]);throw Error(x);}
const mod=(x,n)=>((x%n)+n)%n;
function pred(s,l,mode){let u=mod(s,Yq)*24/Yq,sol=(u<12?1:-1)*interp(sn,u%12)/F;let ph=mod(l+sol,Lq);let t=interp(tn,ph*Lc/Lq)/F;let shifted=interp(tn,mod(ph+Lq/2,Lq)*Lc/Lq)/F;let a=interp(an,ph*27.555/Lq)/100/(360/Mq),raw=interp(tn,mod(l,Lq)*Lc/Lq)/F;return 24*({plain:0,solar:sol,lunar:raw,joint:sol+t,angle:sol-a,reverse:sol-t,halfshift:sol+shifted,angleReverse:sol+a,reverseNoSolarIndex:sol-raw,reverseNoSolar:-raw}[mode]);}
const modes=["plain","solar","lunar","joint","angle","reverse","halfshift","angleReverse","reverseNoSolarIndex","reverseNoSolar"];
const qf=720000n,Y=262976040n,M=21262028n,L=19839309n,A=72698457n*Y,P=A-A%M,base=2072048-Number(A/qf-P/qf)+Number(P%qf)/720000;
function jul(y,m,d){let a=Math.floor((14-m)/12);y=y+4800-a;m=m+12*a-3;return d+Math.floor((153*m+2)/5)+365*y+Math.floor(y/4)-32083;}
const ev=events.map(([type,y,m,d,res])=>{let j=jul(y,m,d),half=type==="L"?M/2n:0n,k=BigInt(Math.round((j-base-Number(half)/720000)/(Number(M)/720000))),p=P+k*M+half;const mm=(x,n)=>(x%n+n)%n;return {type,j,k:Number(k),res,s:Number(mm(p-A,Y))/720000,l:Number(mm(p,L))/720000}});
if(rows.length!==37||ev.length!==33)throw Error("size");
for(const mode of modes){let counts={},es={};for(const y of [960,961,962]){let r=rows.filter(x=>x.year===y).map(x=>{let h=pred(x.s,x.l,mode),[lo,hi]=x.intervalGeo;return {label:x.label,h,ok:h>lo&&h<=hi}});counts[y]={ok:r.filter(v=>v.ok).length,bad:r.filter(v=>!v.ok)};}for(const type of ["S","L"]){let a=ev.filter(x=>x.type===type).map(x=>pred(x.s,x.l,mode)-x.res);es[type]={mae:a.reduce((s,v)=>s+Math.abs(v),0)/a.length,max:Math.max(...a.map(Math.abs))};}console.log(JSON.stringify({mode,counts,es}));}
let difference=[];for(let i=0;i<10000;i++){let x=i*Lc/10000;difference.push((interp(tn,x)+interp(tn,mod(x+Lc/2,Lc)))*24/F);}
console.log({Lc,Lq,diffsec:(Lq-Lc)*86400,max:Math.max(...difference.map(Math.abs)),mae:difference.reduce((s,v)=>s+Math.abs(v),0)/difference.length});
