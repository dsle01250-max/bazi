"use strict";
/* P173 [ChatGPT-Web], 2026-11-21.
   E1 official modern ephemeris/civil-calendar/time-rule inputs only.
   Explicitly scoped: Beijing civil clock in calendar year 1987; not a generic timezone engine.
   Sources: HKO 1987 lunar table, NAOJ 1987 24 terms, Beijing 1987 DST notice.
   No ancient real-person chart; no inference to 太乙命法月卦.
*/
const ASSERT = (ok, what) => { if (!ok) throw Error("P173 TEST_FAILED: " + what); };
const RISSYU_UTC = Date.parse("1987-08-08T01:29:00Z");
const LEAP6_BEG = Date.parse("1987-07-26T00:00:00+08:00");
const LEAP6_END = Date.parse("1987-08-24T00:00:00+08:00");
function beijingClock1987ToUTC(wall, fold = null) {
  if (!/^1987-\d\d-\d\dT\d\d:\d\d:\d\d$/.test(wall)) throw Error("OUT_OF_DOMAIN_1987_BEIJING");
  const apparent = Date.parse(wall + "Z");
  if (!Number.isFinite(apparent) || new Date(apparent).toISOString().slice(0, 19) !== wall) {
    throw Error("INVALID_CIVIL_DATE");
  }
  let offsetHours;
  const isFold = wall >= "1987-09-13T01:00:00" && wall < "1987-09-13T02:00:00";
  if (wall < "1987-04-12T02:00:00") offsetHours = 8;
  else if (wall < "1987-04-12T03:00:00") throw Error("NONEXISTENT_LOCAL_TIME");
  else if (wall < "1987-09-13T01:00:00") offsetHours = 9;
  else if (isFold) {
    if (fold === "earlier") offsetHours = 9;
    else if (fold === "later") offsetHours = 8;
    else throw Error("AMBIGUOUS_LOCAL_TIME");
  } else offsetHours = 8;
  if (fold !== null && !isFold) throw Error("UNEXPECTED_FOLD");
  return { utc: new Date(apparent - offsetHours * 3600000).toISOString(), offset_hours: offsetHours };
}
function threeScopedRegisters(utcISO) {
  const t = Date.parse(utcISO);
  if (!Number.isFinite(t) || t < LEAP6_BEG || t >= LEAP6_END) throw Error("OUT_OF_1987_LEAP6_REFERENCE");
  const solar = t < RISSYU_UTC ? "未" : "申";
  return {
    // 1987-08-08 is 闰六月十四 in HKO's civil-date table; lunar reference is a separately supplied calendar.
    hko_lunar_label: "闰六月",
    solar_jie_month_branch: solar,
    cited_ziwei_ming_shen_month: 7,
    taiyi_mingfa_month_gua: "UNDETERMINED"
  };
}
function runP173() {
  const tests = [];
  function equal(actual, wanted, label) {
    ASSERT(actual === wanted, label + " [" + actual + " vs " + wanted + "]");
    tests.push(label);
  }
  function expectError(fn, wanted, label) {
    let received = "NO_ERROR";
    try { fn(); } catch (e) { received = e.message; }
    equal(received, wanted, label);
  }
  const correct = beijingClock1987ToUTC("1987-08-08T10:00:00");
  const erroneous = new Date(Date.parse("1987-08-08T10:00:00+08:00")).toISOString();
  equal(correct.utc, "1987-08-08T01:00:00.000Z", "1987 Beijing civil wall clock is UTC+9");
  equal(correct.offset_hours, 9, "1987 summer UTC offset");
  equal(threeScopedRegisters(correct.utc).solar_jie_month_branch, "未", "correct pre-Rissyu solar month");
  equal(erroneous, "1987-08-08T02:00:00.000Z", "wrongly assumed fixed UTC+8");
  equal(threeScopedRegisters(erroneous).solar_jie_month_branch, "申", "negative control: month flips when DST ignored");
  equal(threeScopedRegisters(correct.utc).cited_ziwei_ming_shen_month, 7, "source-scoped leap Ziwei month");
  equal(threeScopedRegisters(erroneous).cited_ziwei_ming_shen_month, 7, "Ziwei month does not depend on this solar boundary");
  equal(threeScopedRegisters(correct.utc).taiyi_mingfa_month_gua, "UNDETERMINED", "do not import another module's rule");
  equal(threeScopedRegisters(beijingClock1987ToUTC("1987-08-08T10:28:59").utc).solar_jie_month_branch, "未", "one second before Rissyu");
  equal(threeScopedRegisters(beijingClock1987ToUTC("1987-08-08T10:29:00").utc).solar_jie_month_branch, "申", "at exact Rissyu boundary");
  equal(threeScopedRegisters(beijingClock1987ToUTC("1987-08-08T10:29:01").utc).solar_jie_month_branch, "申", "one second after Rissyu");
  equal(beijingClock1987ToUTC("1987-04-12T01:59:59").utc, "1987-04-11T17:59:59.000Z", "spring clock immediately before gap");
  expectError(() => beijingClock1987ToUTC("1987-04-12T02:30:00"), "NONEXISTENT_LOCAL_TIME", "spring skipped hour rejected");
  equal(beijingClock1987ToUTC("1987-04-12T03:00:00").utc, "1987-04-11T18:00:00.000Z", "spring clock immediately after gap");
  expectError(() => beijingClock1987ToUTC("1987-09-13T01:30:00"), "AMBIGUOUS_LOCAL_TIME", "autumn repeated hour needs fold");
  equal(beijingClock1987ToUTC("1987-09-13T01:30:00", "earlier").utc, "1987-09-12T16:30:00.000Z", "autumn earlier offset UTC+9");
  equal(beijingClock1987ToUTC("1987-09-13T01:30:00", "later").utc, "1987-09-12T17:30:00.000Z", "autumn later offset UTC+8");
  equal(beijingClock1987ToUTC("1987-09-13T02:00:00").utc, "1987-09-12T18:00:00.000Z", "autumn after fold");
  expectError(() => beijingClock1987ToUTC("1987-02-30T10:00:00"), "INVALID_CIVIL_DATE", "invalid Gregorian date rejected");
  expectError(() => beijingClock1987ToUTC("1988-08-08T10:00:00"), "OUT_OF_DOMAIN_1987_BEIJING", "year-specific rule rejects other years");
  expectError(() => beijingClock1987ToUTC("1987-08-08T10:00:00", "earlier"), "UNEXPECTED_FOLD", "fold only permitted for repeated hour");
  expectError(() => threeScopedRegisters("1987-01-01T00:00:00Z"), "OUT_OF_1987_LEAP6_REFERENCE", "lunar reference scope enforced");
  return {
    status: "PASS", tests: tests.length, civil_input: "1987-08-08T10:00:00 Beijing clock",
    correct_utc: correct.utc, incorrect_assumed_utc: erroneous,
    Rissyu_utc: new Date(RISSYU_UTC).toISOString(),
    correct_solar_branch: "未", wrong_solar_branch: "申", cited_Ziwei_month: 7,
    taiyi_mingfa_month_gua: "UNDETERMINED", ancient_E3: 0
  };
}
if (typeof module !== "undefined" && module.exports) module.exports = {beijingClock1987ToUTC, threeScopedRegisters, runP173};
if (typeof require !== "undefined" && typeof module !== "undefined" && require.main === module) console.log(JSON.stringify(runP173(), null, 2));
