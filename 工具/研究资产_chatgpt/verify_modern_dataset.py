# One-time migration reproducer; default is verify only (no ephemeris calculation).
import argparse, csv, hashlib, io, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
TARGET=ROOT/"数据/研究资产_chatgpt/modern_phases_1093_1102_v1.csv"
EXPECTED="8f3f89cc387f7e82194e8426454828ae2d7b2e04664aa447d474eac03acfcf13"
def digest(x): return hashlib.sha256(x).hexdigest()
def reconstruct():
    import swisseph as swe
    from scipy.optimize import brentq
    U=12030; A=5944808; S=355253/U; t0=-(A*4393880%355253)/U
    def wrap(x): return (x+180)%360-180
    def lon(t,b): return swe.calc(t,b,swe.FLG_MOSEPH)[0][0]
    sol=brentq(lambda t:wrap(lon(t,swe.SUN)-270),swe.julday(1091,12,16,0,swe.JUL_CAL)-5,swe.julday(1091,12,16,0,swe.JUL_CAL)+5)
    out=["phase_index,julian_year,prior_split,jd_tt_minus_2120600_days,moon_minus_mean_node_deg,moon_lat_deg"]
    for j in range(96,548,2):
        t=t0+j*S/4
        rt=brentq(lambda z:wrap(lon(z,swe.MOON)-lon(z,swe.SUN)-(j%4)*90),sol+t-3,sol+t+3)
        beta=round(swe.calc(rt,swe.MOON,swe.FLG_MOSEPH)[0][1],9)
        true=round((lon(rt,swe.MOON)-lon(rt,swe.MEAN_NODE))%360,9)
        y=swe.revjul(rt,swe.JUL_CAL)[0]
        split="train" if y==1094 else "historical_holdout" if y>=1095 else "outside"
        out.append(f"{j},{y},{split},{round(rt,9)-2120600:.6f},{true:.6f},{beta:.6f}")
    return ("\n".join(out)+"\n").encode()
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--independent-regression",action="store_true",help="Explicitly repeat modern roots for reproducibility audit only")
    args=ap.parse_args()
    data=TARGET.read_bytes()
    assert digest(data)==EXPECTED, "frozen dataset corrupted"
    print("REUSE",len(list(csv.DictReader(io.StringIO(data.decode())))),digest(data))
    if args.independent_regression:
        new=reconstruct()
        assert digest(new)==EXPECTED, "independent numerical environment differs; register variant rather than overwrite"
        print("REGRESSION: identical; original frozen asset not overwritten")
