#!/usr/bin/env python3
"""Build the travel map from the photo catalog (read-only).
   python3 build.py            -> index.html (PUBLIC: coordinates rounded to ~11 km)  +  index.local.html (exact, private)
"""
import sqlite3, json, math, datetime as dt, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
CAT = os.path.join(HERE, "..", "catalog", "catalog.db")
ISO3 = dict(AT="AUT",AU="AUS",BE="BEL",BY="BLR",CH="CHE",CN="CHN",CU="CUB",CZ="CZE",DE="DEU",DK="DNK",DO="DOM",ES="ESP",FR="FRA",GB="GBR",GR="GRC",
 HK="HKG",HT="HTI",HU="HUN",ID="IDN",IE="IRL",IT="ITA",JM="JAM",KR="KOR",KZ="KAZ",MM="MMR",MO="MAC",MT="MLT",MX="MEX",MY="MYS",NL="NLD",PE="PER",PL="POL",
 PT="PRT",QA="QAT",RO="ROU",RU="RUS",SE="SWE",SG="SGP",SI="SVN",SK="SVK",TH="THA",TR="TUR",US="USA",VA="VAT",VN="VNM",JP="JPN",CA="CAN",NO="NOR",FI="FIN",
 AE="ARE",EG="EGY",MA="MAR",IN="IND",LK="LKA",NP="NPL",KH="KHM",LA="LAO",PH="PHL",TW="TWN",NZ="NZL",BR="BRA",AR="ARG",CL="CHL",CO="COL",CR="CRI",PA="PAN",
 HR="HRV",RS="SRB",BG="BGR",UA="UKR",LT="LTU",LV="LVA",EE="EST",IS="ISL",LU="LUX",LI="LIE",MC="MCO",CY="CYP",IL="ISR",JO="JOR",GE="GEO",AM="ARM",UZ="UZB")
def hav(a,b,c,d):
    r=math.pi/180; x=math.sin((c-a)*r/2)**2+math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2; return 12742*math.asin(math.sqrt(x))
def day(t): return (dt.date.fromisoformat(t[:10])-dt.date(2000,1,1)).days
db=sqlite3.connect(f"file:{CAT}?mode=ro",uri=True,timeout=60)
rows=db.execute("""select coalesce(f.sha256,'id'||f.id),p.taken_at,p.lat,p.lon,p.country_code from photo p join files f on f.id=p.file_id
 where f.missing=0 and p.lat is not null and p.lon is not null and p.taken_at>='2003'""").fetchall()
seen={}
for sha,t,la,lo,cc in rows: seen.setdefault(sha,(t,la,lo,cc))
pts=sorted(seen.values()); print(len(pts),"unique GPS items")
def stops_for(prec):
    out=[]
    for t,la,lo,cc in pts:
        d=day(t)
        if prec is not None: la,lo=round(la,prec),round(lo,prec)
        if out and hav(out[-1]["la"],out[-1]["lo"],la,lo)<25:
            s=out[-1]; s["n"]+=1; s["t1"]=d; s["la"]+=(la-s["la"])/s["n"]; s["lo"]+=(lo-s["lo"])/s["n"]
        else: out.append(dict(la=la,lo=lo,t0=d,t1=d,n=1,cc=ISO3.get(cc,"")))
    return [[round(s["la"],1 if prec is not None else 3),round(s["lo"],1 if prec is not None else 3),s["t0"],s["t1"],s["n"],s["cc"]] for s in out]
world=json.load(open(os.path.join(HERE,"world.geo.json")))
def rnd(c): return [round(c[0],2),round(c[1],2)]+[]
for f in world["features"]:
    g=f["geometry"]; f["properties"]={"n":f["properties"]["name"]}
    g["coordinates"]=json.loads(json.dumps(g["coordinates"]),parse_float=lambda x:round(float(x),2))
W=json.dumps(world,separators=(",",":"))
tpl=open(os.path.join(HERE,"template.html")).read()
for name,prec in (("index.html",1),("index.local.html",None)):
    d=json.dumps({"stops":stops_for(prec),"epoch":"2000-01-01","points":len(pts)},separators=(",",":"))
    open(os.path.join(HERE,name),"w").write(tpl.replace("/*__WORLD__*/null",W).replace("/*__DATA__*/null",d).replace("__PRIVACY__","Positions rounded to about 11 km" if prec is not None else "Exact positions: private"))
    print(name,os.path.getsize(os.path.join(HERE,name))//1024,"KB")
