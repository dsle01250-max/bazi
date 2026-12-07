// GZ898 reuses frozen GZ241 source branch fields.
const frozen=[
  {
    "n": 0,
    "f": 0,
    "source": "未"
  },
  {
    "n": 0,
    "f": 1,
    "source": "巳"
  },
  {
    "n": 1,
    "f": 0,
    "source": "午"
  },
  {
    "n": 1,
    "f": 1,
    "source": "申"
  },
  {
    "n": 2,
    "f": 0,
    "source": "酉"
  },
  {
    "n": 2,
    "f": 1,
    "source": "未"
  },
  {
    "n": 3,
    "f": 0,
    "source": "申"
  },
  {
    "n": 3,
    "f": 1,
    "source": "戌"
  },
  {
    "n": 4,
    "f": 0,
    "source": "亥"
  },
  {
    "n": 4,
    "f": 1,
    "source": "酉"
  },
  {
    "n": 5,
    "f": 0,
    "source": "戌"
  },
  {
    "n": 5,
    "f": 1,
    "source": "子"
  },
  {
    "n": 6,
    "f": 0,
    "source": "丑"
  },
  {
    "n": 6,
    "f": 1,
    "source": "亥"
  },
  {
    "n": 7,
    "f": 0,
    "source": "子"
  },
  {
    "n": 7,
    "f": 1,
    "source": "寅"
  },
  {
    "n": 8,
    "f": 0,
    "source": "卯"
  },
  {
    "n": 8,
    "f": 1,
    "source": "丑"
  },
  {
    "n": 9,
    "f": 0,
    "source": "寅"
  },
  {
    "n": 9,
    "f": 1,
    "source": "辰"
  },
  {
    "n": 10,
    "f": 0,
    "source": "巳"
  },
  {
    "n": 10,
    "f": 1,
    "source": "卯"
  },
  {
    "n": 11,
    "f": 0,
    "source": "辰"
  },
  {
    "n": 11,
    "f": 1,
    "source": "午"
  }
];
function run(frozen){
 const b="子丑寅卯辰巳午未申酉戌亥",m=(x,n=12)=>(x%n+n)%n;
 const rows=frozen.map(x=>{const even=(x.n%2===x.f),k=even?8:6,inc=b[m(x.n+k-1)],exc=b[m(x.n+k)],rev=b[m(x.n-k+1)];return {...x,k,inclusive:inc,exclusive:exc,reverse:rev,match:inc===x.source}});
 const counts={n:rows.length,inclusive:rows.filter(x=>x.match).length,exclusive:rows.filter(x=>x.exclusive===x.source).length,reverse:rows.filter(x=>x.reverse===x.source).length};
 const anchor={input:"未",sex:"男",polarity:"阴",inclusive:b[m(7+6-1)],exclusive:b[m(7+6)],reverse:b[m(7-6+1)]};
 const collision=[0,12,24,36,48].map(n=>({n,stem:"甲乙丙丁戊己庚辛壬癸"[n%10],branch:b[n%12],male:b[m(n+7)]}));
 const checks={n24:counts.n===24,inclusive24:counts.inclusive===24,exclusive0:counts.exclusive===0,reverse0:counts.reverse===0,nativeAnchor:anchor.inclusive==="子",anchorRejectExclusive:anchor.exclusive!=="子",anchorRejectReverse:anchor.reverse!=="子",branchCollision:new Set(collision.map(x=>x.male)).size===1&&new Set(collision.map(x=>x.stem)).size===5};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({counts,anchor,checks}));return {scope:"Longshou received text branch-level inclusive counting, comparison to frozen GZ241 JP source field, not independent new historical cases; 60-cycle stem collision synthetic",rows,counts,anchor,collision,checks};
}
console.log(JSON.stringify(run(frozen),null,2));
