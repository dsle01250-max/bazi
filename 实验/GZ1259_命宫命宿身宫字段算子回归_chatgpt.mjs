// GZ1259: field identity and operator discrimination.
// Reuses frozen P85/P88/P27 inputs; no ephemeris and no full-domain enumeration.
const BR = [..."子丑寅卯辰巳午未申酉戌亥"];
const ZODIAC = ["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"];
const mod = (n, m = 12) => ((n % m) + m) % m;
const branchOfSign = sign => BR[mod(10 - ZODIAC.indexOf(sign))];
const signOfBranch = branch => ZODIAC[mod(10 - BR.indexOf(branch))];

const H = BR.indexOf("丑");
const S = BR.indexOf(branchOfSign("Capricorn"));
const L = BR.indexOf(branchOfSign("Sagittarius"));
const A = BR.indexOf(branchOfSign("Scorpio"));

const M_sun_to_mao = mod(S + BR.indexOf("卯") - H);
const B_moon_direct = L;
const B_moon_to_you = mod(L + BR.indexOf("酉") - H);
const B_opposite_asc = mod(A + 6);

const p4071M = BR.indexOf(branchOfSign("Scorpio"));
const p4071B = mod(p4071M + 6);
const p4071ThirdClauseMoonSign = BR.indexOf(branchOfSign("Virgo"));

const output = {
  experiment: "GZ1259 minimal field/operator discrimination; no new ephemeris",
  branch_order: BR.join(""),
  inputs_1113: {
    birth_record: "Ten'ei 3, 12/25, 01:00–03:00 (丑时); published conversion 1113-01-15 not independently revalidated",
    source_witness: "Zoku Gunsho Ruiju vol.908; 1927 edition vol.31 upper, printed p.429 start; manuscript copy status and image access unresolved",
    historical_ascendant: "Scorpio / 蝎虫宫 / 卯",
    historical_moon_sign: "Sagittarius / 人马宫 / 寅",
    historical_moon_station: "Tail / 尾宿 4.93° / Mūla",
    conditional_sun_sign: "Capricorn / 丑",
    note: "Sun sign and true ASC are frozen from P88's conditional Swiss/Moshier reconstruction using the published date conversion and assumed Kyoto coordinates; birth location, time standard and date conversion remain unverified."
  },
  operators_1113: {
    ascendant_natal_palace: {
      source_label: "本命宮",
      anchor: "eastern horizon / rising sign",
      value: "Scorpio / 卯",
      evidence: "Kotyk 2018 p.65; P88 conditional true ASC also Scorpio"
    },
    natal_mansion: {
      source_label: "本命宿",
      anchor: "Moon's actual lunar mansion",
      value: "Tail / 尾宿 4.93° / Mūla",
      evidence: "Kotyk 2018 p.65; Yano 1986 p.32"
    },
    natal_presiding_sign_body_candidate: {
      source_label: "本主宮",
      anchor: "Moon's zodiac sign",
      value: "Sagittarius / 人馬宮 / 寅",
      evidence: "Kotyk 2018 p.65; Kotyk links Moon-sign to Lingtai Jing's 身宮"
    }
  },
  conditional_operators: {
    solar_sign_to_mao: {
      formula: "M = S + 卯 - H (mod 12)",
      inputs: { S: "Capricorn / 丑", H: "丑", target: "卯" },
      output: BR[M_sun_to_mao],
      zodiac: signOfBranch(BR[M_sun_to_mao]),
      matches_historical_ascendant: M_sun_to_mao === A,
      interpretation: "Matches the reported Scorpio/卯, but does not discriminate solar-to-卯 from a true-ASC input in this chart."
    },
    moon_sign_direct_body: {
      formula: "B = L",
      input: "Moon sign Sagittarius / 寅",
      output: BR[B_moon_direct],
      zodiac: signOfBranch(BR[B_moon_direct]),
      matches_reported_presiding_sign: B_moon_direct === L
    },
    moon_to_you_rotated_body: {
      formula: "B = L + 酉 - H (mod 12)",
      inputs: { L: "Sagittarius / 寅", H: "丑", target: "酉" },
      output: BR[B_moon_to_you],
      zodiac: signOfBranch(BR[B_moon_to_you]),
      recorded_in_1113_chart: false,
      source_scope: "later Star Xue Da Cheng alternative; not retrojected onto the 1113 chart"
    },
    opposite_of_ascendant_body: {
      formula: "B = A + 6 (mod 12)",
      inputs: { A: "Scorpio / 卯" },
      output: BR[B_opposite_asc],
      zodiac: signOfBranch(BR[B_opposite_asc]),
      recorded_in_1113_chart: false,
      source_scope: "separate P.4071 reconstruction; not retrojected onto the 1113 chart"
    },
    zitang_mingsu: {
      formula: "Sun's 宫宿 + birth-time operation -> 命宿",
      output: null,
      blocked_by: [
        "1113 chart's 本命宿 is Moon's nakṣatra, not proven to be 紫唐经命宿",
        "the exact solar lodge anchor and source-specific time-to-lodge direction/boundary are not registered for this case"
      ]
    },
    moon_time_lodge: {
      formula: "Moon's sign -> 身宫; add birth time -> 见生之宿",
      output: null,
      blocked_by: [
        "the 1113 chart's 本命宿 is a direct Moon-station field",
        "the source-specific hour-to-lodge operation and mansion boundary are not resolved"
      ]
    }
  },
  control_p4071: {
    document_role: "same-native birth data and fate/body-house text dossier; not a complete extant natal chart",
    natal_chart_diagram_provided: false,
    birth_record: "930-10-03; 庚寅丙戌己巳; 房日兔; 申时",
    reported_fate_house: "Scorpio / 天蝎宫 / 卯 (P.4071 命宫日 section)",
    reported_body_house: "Taurus / 金牛宫 / 酉 (P.4071 身宫日 section)",
    birth_lodge_anchor: "Fang / 房宿 (first, second, fourth clauses per Ge 2025)",
    alternate_moon_clause: "Wing / 翼宿; Virgo / 双女宫 (third clause; Ge suggests a Daji Jing-derived entry, not a secure same-moment lunar position)",
    sun_position_clause: "Sun at 8° Jiao / Libra, according to the eleven-luminary section",
    interpretations: {
      Niu2016: "Fate House mostly means Sun sign (Libra), but the Fate-House text says Scorpio; Body House text says Taurus, while the traditional Moon-sign definition would yield Virgo. Niu leaves different definitions or lunar ephemerides open.",
      Ge2025: "Fang-day-lodge -> Scorpio Fate House; Taurus Body House is the opposite of Scorpio. The Wing/Virgo clause is hypothesized to derive from Daji Jing."
    },
    computed_opposite_of_scoprio: BR[p4071B],
    third_clause_sign_branch: BR[p4071ThirdClauseMoonSign],
    opposite_matches_reported_body: p4071B === BR.indexOf("酉"),
    operator_is_disputed: true,
    evidence: "Niu 2016 pp.547-549 and manuscript-division note (natal chart declared but not provided); Ge 2025 offers a competing reading. Identity as Cao Yanguong remains a hypothesis."
  },
  assertions: {
    sun_to_mao_matches_1113_asc: M_sun_to_mao === A,
    direct_moon_body_matches_1113_presiding_sign: B_moon_direct === L,
    three_body_operators_distinct: new Set([B_moon_direct, B_moon_to_you, B_opposite_asc]).size === 3,
    p4071_opposite_matches_reported_body: p4071B === BR.indexOf("酉"),
    p4071_operator_disagreement_preserved: true
  },
  verdict: {
    three_distinct_registers_in_one_chart: true,
    strict_same_semantics_as_Lingtai_Zitang_three_registers: false,
    reason: "1113 is a strong three-register near-match: 本命宮=Ascendant, 本命宿=Moon's mansion, 本主宮=Moon's sign/body-sign. But 本命宿 is not the 紫唐经 命宿 generated from Sun's 宫宿 plus birth time; the Moon-derived time-lodge 见生之宿 is yet another field.",
    evidence_grade: "E1 operator arithmetic + E2 published chart/transcription; E3-E5 open."
  }
};
if (!Object.values(output.assertions).every(Boolean)) throw new Error("GZ1259 regression failed");
console.log(JSON.stringify(output, null, 2));
