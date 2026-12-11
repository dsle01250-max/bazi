// IR067: exact mean lunar lattice and independent solar anchor. No fitted phase.
const D=8400,Y=3068055,M=248057,V=30*D-M,N=y=>7070138+y-822,F=Math.floor,mod=(a,b)=>(a%b+b)%b;
const data=[{y:998,m:7,l:[30,30,29,30,30,29],anchor:[11,26],sy:999,k:0,obs:[[7,3],[9,6],[11,10]]},{y:999,m:7,l:[30,29,30,30,30,29],anchor:[11,7],sy:1000,k:0,obs:[[9,1],[11,4]]},{y:1000,m:1,l:[30,29,30,29,29,30],anchor:[2,9],sy:1000,k:6,obs:[[1,8],[3,12],[5,16]]},{y:1004,m:1,l:[29,30,29,30,30,29],anchor:[2,24],sy:1004,k:6,obs:[[1,8],[3,12],[5,16]]},{y:1005,m:1,l:[29,30,29,30,29,30],anchor:[2,5],sy:1005,k:6,obs:[[3,5],[5,9]],paperMissing:[[1,1]]}];
function duplicate(t){const f=mod(t,D);return f<V?F(t/D)+F(30*f/V):null}
function grid(t){const ds=Array.from({length:31},(_,k)=>F((30*t+k*M)/(30*D)));return ds.slice(1).filter((d,i)=>d===ds[i])}
function evaluate(r){
 const offset=([m,d])=>r.l.slice(0,m-r.m).reduce((a,b)=>a+b,0)+d-1,W=F((24*N(r.sy)*Y+r.k*Y)/(24*D)),lo=W-offset(r.anchor),hi=lo+r.l.reduce((a,b)=>a+b,0),dates=r.obs.map(offset);
 const label=x=>{let i=0;while(i<r.l.length&&x>=r.l[i]){x-=r.l[i];i++}return [r.m+i,x+1]};
 const abs=[],copy=[],months=[];
 for(let j=F(lo*D/M)-1;j<=F(hi*D/M)+1;j++){const d=duplicate(j*M);if(d!==null&&d>=lo&&d<hi)abs.push(d-lo)}
 for(let i=0;i<r.l.length;i++){const d=lo+offset([r.m+i,1]),j=Math.round(d*D/M),t=j*M,f=mod(t,D),s=F(t/D),v=f<V?F(30*f/V):null;if(v!==null&&d+v<hi)copy.push(d+v-lo);months.push({m:r.m+i,f,mean:s-lo,civil:d-lo,shift:d-s,v,abs:v===null?null:s+v-lo,copy:v===null?null:d+v-lo})}
 const score=p=>({matches:dates.filter(x=>p.includes(x)).length,extra:p.filter(x=>!dates.includes(x)).map(label),missing:dates.filter(x=>!p.includes(x)).map(label),predicted:p.map(label)});
 return {year:r.y,anchor:r.anchor,observed:r.obs,months,absolute:score(abs),ordinalCopy:score(copy),paperMissing:r.paperMissing??[]};
}

const added=[
  {
    "y": 1007,
    "m": 7,
    "l": [
      29,
      30,
      30,
      30,
      29,
      30
    ],
    "anchor": [
      11,
      5
    ],
    "sy": 1008,
    "k": 0,
    "obs": [
      [
        8,
        1
      ],
      [
        10,
        4
      ],
      [
        12,
        8
      ]
    ]
  },
  {
    "y": 1008,
    "m": 7,
    "l": [
      30,
      29,
      30,
      30,
      29,
      30
    ],
    "anchor": [
      11,
      16
    ],
    "sy": 1009,
    "k": 0,
    "obs": [
      [
        8,
        23
      ],
      [
        10,
        27
      ]
    ],
    "uncertain": [
      [
        10,
        27
      ]
    ]
  },
  {
    "y": 1009,
    "m": 7,
    "l": [
      29,
      29,
      30,
      30,
      29,
      30
    ],
    "anchor": [
      11,
      27
    ],
    "sy": 1010,
    "k": 0,
    "obs": [
      [
        7,
        13
      ],
      [
        9,
        17
      ],
      [
        11,
        21
      ]
    ]
  },
  {
    "y": 1010,
    "m": 1,
    "l": [
      30,
      30,
      29,
      30,
      29,
      29,
      30
    ],
    "anchor": [
      2,
      30
    ],
    "sy": 1010,
    "k": 6,
    "obs": [
      [
        1,
        25
      ],
      [
        3,
        28
      ],
      [
        6,
        2
      ]
    ],
    "names": [
      "1",
      "2",
      "闰2",
      "3",
      "4",
      "5",
      "6"
    ]
  },
  {
    "y": 1011,
    "m": 1,
    "l": [
      30,
      29,
      30,
      30,
      29,
      29
    ],
    "anchor": [
      2,
      11
    ],
    "sy": 1011,
    "k": 6,
    "obs": [
      [
        1,
        18
      ],
      [
        3,
        22
      ],
      [
        5,
        26
      ]
    ]
  },
  {
    "y": 1012,
    "m": 1,
    "l": [
      30,
      29,
      30,
      30,
      29,
      30
    ],
    "anchor": [
      2,
      22
    ],
    "sy": 1012,
    "k": 6,
    "obs": [
      [
        2,
        12
      ],
      [
        4,
        15
      ],
      [
        6,
        19
      ]
    ]
  },
  {
    "y": 1018,
    "m": 1,
    "l": [
      30,
      29,
      30,
      29,
      29,
      30,
      29
    ],
    "anchor": [
      2,
      28
    ],
    "sy": 1018,
    "k": 6,
    "obs": [
      [
        2,
        28
      ],
      [
        5,
        2
      ],
      [
        7,
        6
      ]
    ],
    "names": [
      "1",
      "2",
      "3",
      "4",
      "闰4",
      "5",
      "6"
    ]
  },
  {
    "y": 1019,
    "m": 7,
    "l": [
      29,
      29,
      30,
      29,
      30,
      30
    ],
    "anchor": [
      11,
      19
    ],
    "sy": 1020,
    "k": 0,
    "obs": [
      [
        9,
        4
      ],
      [
        11,
        7
      ]
    ]
  },
  {
    "y": 1020,
    "m": 1,
    "l": [
      30,
      29,
      30,
      29,
      30,
      29
    ],
    "anchor": [
      2,
      20
    ],
    "sy": 1020,
    "k": 6,
    "obs": [
      [
        1,
        11
      ],
      [
        3,
        15
      ],
      [
        5,
        19
      ]
    ]
  }
];
const all=data.concat(added),rows=all.map(evaluate);
const score=rs=>Object.fromEntries(['absolute','ordinalCopy'].map(k=>[k,{hits:rs.reduce((s,r)=>s+r[k].matches,0),extra:rs.reduce((s,r)=>s+r[k].extra.length,0),missing:rs.reduce((s,r)=>s+r[k].missing.length,0)}]));
const name=(r,m)=>r.names?r.names[m-r.m]:String(m);
const disagreements=[];
for(let i=0;i<all.length;i++){
 const r=all[i],p=rows[i];p.monthNames=r.names??r.l.map((_,i)=>String(i+r.m));p.uncertain=r.uncertain??[];
 for(const x of p.months){if(x.v===null||x.shift===0)continue;
  const abs=x.abs,copy=x.copy,offset=([m,d])=>r.l.slice(0,m-r.m).reduce((s,x)=>s+x,0)+d-1,ob=r.obs.map(offset);
  disagreements.push({year:r.y,producerMonth:name(r,x.m),meanRemainder:x.f,offset:x.v,shift:x.shift,abs,copy,absoluteObserved:ob.includes(abs),copyObserved:ob.includes(copy)});
 }
}
const oldScore=score(rows.slice(0,5)),newScore=score(rows.slice(5)),total=score(rows);
const strictAdded=added.map(r=>({...r,obs:r.obs.filter(md=>!(r.uncertain??[]).some(u=>u.join()==md.join()))}));
const strictNew=score(strictAdded.map(evaluate));
const checks={unchangedOldAbsolute:oldScore.absolute.hits===12,unchangedOldCopy:oldScore.ordinalCopy.hits===13,addedAbsoluteAll:newScore.absolute.missing===0,addedCopyAll:newScore.ordinalCopy.missing===0,addedCopyNoExtra:newScore.ordinalCopy.extra===0,allShiftCasesSupportCopy:disagreements.every(x=>x.copyObserved&&!x.absoluteObserved),bothShiftSigns:disagreements.some(x=>x.shift===1)&&disagreements.some(x=>x.shift===-1),all39Explained:total.ordinalCopy.extra===0&&total.ordinalCopy.missing===0};
console.log(JSON.stringify({scope:'IR067 evaluate unchanged; tables 6–19, anchors and lengths external; ordinal indices mapped via monthNames; 1008 10/27 uncertain',sourceBlob:'a204646dbf8e855e4b93aa1a657322117eaa9b99',oldScore,newScore,total,strictNew,disagreements,rows,checks},null,2));
