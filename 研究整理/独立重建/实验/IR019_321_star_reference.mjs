function run(input){
const w=x=>(x%360+360)%360;
const interval=(p,s,pad=0)=>{const [a,b]=p,[l,t,r]=s;let low=l===t?-Infinity:(l+t)/2,high=r===t?Infinity:(r+t)/2;return {nearestPossible:a-pad<=high&&b+pad>=low,nearestAllAmongTriplet:a-pad>=low&&b+pad<=high,bracketPossible:a-pad<=r&&b+pad>=l,nearestDomain:[Number.isFinite(low)?low:null,Number.isFinite(high)?high:null],bracketDomain:[l,r],minDistance:Math.max(a-t,t-b,0),equalLongitude:t===l||t===r}};
const rows=input.map(x=>{let base=x.rel.map(([,d,m])=>w(122.5+d+m/60)),alm=x.alm.map(([d,m])=>d+m/60);let variants=Object.fromEntries([["printed",x.printed],["A20minus114",base.map(v=>v-1.9)],["A20plus114",base.map(v=>v+1.9)],["A20plus110_4",base.map(v=>v+1.84)],["AlmMinus114",alm.map(v=>v-1.9)],["AlmPlus114",alm.map(v=>v+1.9)],["AlmPlus110_4",alm.map(v=>v+1.84)]].map(([k,s])=>[k,{stars:s,nominal:interval(x.planet,s),roundingEnvelope:interval(x.planet,s,0.5)}]));return {...x,base,almAbsolute:alm,variants,minusRounded:Math.round(base[1]-1.9),plusRounded:Math.round(base[1]+1.9),offsetPrinted:x.printed[1]-base[1],planetShift:x.sidereal.map((v,i)=>v-x.planet[i]),starShift:x.printedSid.map((v,i)=>v-x.printed[i])}});
const keys=Object.keys(rows[0].variants),score=(key,mode,predicate)=>rows.filter(r=>r.variants[key][mode][predicate]).length;
const scores=Object.fromEntries(keys.map(k=>[k,Object.fromEntries(["nominal","roundingEnvelope"].map(m=>[m,Object.fromEntries(["nearestPossible","nearestAllAmongTriplet","bracketPossible"].map(p=>[p,score(k,m,p)]))]))]));
const roundingCounts=Object.fromEntries(keys.map(k=>[k,rows.reduce((sum,r)=>sum+r.variants[k].stars.filter((s,i)=>Math.round(s)===r.printed[i]).length,0)]));
const checks={seven:rows.length===7,minusTargets:rows.every(r=>r.minusRounded===r.printed[1]),plusTargets:rows.every(r=>r.plusRounded!==r.printed[1]),almMinusAll21:roundingCounts.AlmMinus114===21,almPlusNone:roundingCounts.AlmPlus114===0,sourceColumnDifference:roundingCounts.A20minus114===18,plusImproves:scores.A20plus114.nominal.nearestPossible===5&&scores.A20minus114.nominal.nearestPossible===2,plusSatVenExcluded:["土","金"].every(id=>!rows.find(r=>r.id===id).variants.A20plus114.roundingEnvelope.bracketPossible),differentShifts:rows.every(r=>r.starShift.every(v=>v===4)&&r.planetShift.some(v=>v!==4)),mercuryTie:rows.find(r=>r.id==="水").variants.A20plus114.nominal.equalLongitude,rateArithmetic:scores.A20plus110_4.nominal.nearestPossible===5,roundedEnvelope:scores.A20plus114.roundingEnvelope.bracketPossible===5};
return {scope:"conditional local triplets and reconstructed whole-degree intervals; not global search, independent date, or ancient measured planet longitude; nearest includes ties",input,rows,scores,roundingCounts,checks,failedFirst:{claim:"all 21 A20 minus 114 arcmin round to printed",actual:roundingCounts.A20minus114,pass:false}};
}
const input=[
  {
    "id": "日",
    "n": 163,
    "planet": [
      80,
      82
    ],
    "sidereal": [
      82,
      84
    ],
    "printed": [
      76,
      77,
      80
    ],
    "printedSid": [
      80,
      81,
      84
    ],
    "rel": [
      [
        162,
        315,
        45
      ],
      [
        163,
        316,
        10
      ],
      [
        164,
        319,
        10
      ]
    ],
    "alm": [
      [
        78,
        15
      ],
      [
        78,
        40
      ],
      [
        81,
        40
      ]
    ]
  },
  {
    "id": "月",
    "n": 183,
    "planet": [
      100,
      125
    ],
    "sidereal": [
      102,
      127
    ],
    "printed": [
      109,
      112,
      115
    ],
    "printedSid": [
      113,
      116,
      119
    ],
    "rel": [
      [
        182,
        349,
        10
      ],
      [
        183,
        351,
        40
      ],
      [
        184,
        354,
        50
      ]
    ],
    "alm": [
      [
        111,
        10
      ],
      [
        114,
        10
      ],
      [
        117,
        20
      ]
    ]
  },
  {
    "id": "土",
    "n": 130,
    "planet": [
      33,
      34
    ],
    "sidereal": [
      35,
      36
    ],
    "printed": [
      22,
      23,
      24
    ],
    "printedSid": [
      26,
      27,
      28
    ],
    "rel": [
      [
        129,
        262,
        10
      ],
      [
        130,
        262,
        50
      ],
      [
        131,
        263,
        30
      ]
    ],
    "alm": [
      [
        24,
        20
      ],
      [
        25,
        20
      ],
      [
        26,
        0
      ]
    ]
  },
  {
    "id": "木",
    "n": 15,
    "planet": [
      175,
      176
    ],
    "sidereal": [
      177,
      178
    ],
    "printed": [
      169,
      173,
      175
    ],
    "printedSid": [
      173,
      177,
      179
    ],
    "rel": [
      [
        14,
        48,
        30
      ],
      [
        15,
        52,
        20
      ],
      [
        16,
        54,
        10
      ]
    ],
    "alm": [
      [
        171,
        0
      ],
      [
        174,
        50
      ],
      [
        176,
        40
      ]
    ]
  },
  {
    "id": "火",
    "n": 5,
    "planet": [
      137,
      138
    ],
    "sidereal": [
      139,
      140
    ],
    "printed": [
      127,
      134,
      136
    ],
    "printedSid": [
      131,
      138,
      140
    ],
    "rel": [
      [
        4,
        6,
        40
      ],
      [
        5,
        13,
        50
      ],
      [
        6,
        15,
        0
      ]
    ],
    "alm": [
      [
        129,
        10
      ],
      [
        136,
        20
      ],
      [
        137,
        30
      ]
    ]
  },
  {
    "id": "金",
    "n": 146,
    "planet": [
      50,
      52
    ],
    "sidereal": [
      52,
      54
    ],
    "printed": [
      41,
      44,
      46
    ],
    "printedSid": [
      45,
      48,
      50
    ],
    "rel": [
      [
        145,
        280,
        10
      ],
      [
        146,
        283,
        10
      ],
      [
        147,
        284,
        40
      ]
    ],
    "alm": [
      [
        42,
        40
      ],
      [
        45,
        40
      ],
      [
        47,
        30
      ]
    ]
  },
  {
    "id": "水",
    "n": 175,
    "planet": [
      100,
      103
    ],
    "sidereal": [
      102,
      104
    ],
    "printed": [
      96,
      98,
      98
    ],
    "printedSid": [
      100,
      102,
      102
    ],
    "rel": [
      [
        174,
        335,
        30
      ],
      [
        175,
        337,
        50
      ],
      [
        176,
        337,
        50
      ]
    ],
    "alm": [
      [
        98,
        0
      ],
      [
        100,
        20
      ],
      [
        100,
        20
      ]
    ]
  }
];
const out=run(input);if(!Object.values(out.checks).every(Boolean))process.exitCode=1;console.log(JSON.stringify(out,null,2));
