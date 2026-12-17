import os, time, json
import requests
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
S = requests.Session()
S.headers.update({"User-Agent": UA, "Accept-Language": "hu-HU,hu;q=0.9"})
os.makedirs("probe", exist_ok=True)
hahu = open("tools/hahu_url.txt").read().strip()
targets = {
 "hahu_home": "https://www.hasznaltauto.hu/",
 "hahu_list": hahu,
 "hahu_ad": "https://www.hasznaltauto.hu/szemelyauto/suzuki/swift/suzuki_swift_sedan_1.3_glx-23780719",
 "jofogas_list": "https://auto.jofogas.hu/borsod-abauj-zemplen/auto?max_price=800000",
 "kocsi_list": "https://kocsi.hu/hasznaltauto/borsod-abauj-zemplen-megye",
 "kocsi_search": "https://kocsi.hu/kereso/reszletes",
 "joautok_list": "https://joautok.hu/kereses/borsod-abauj-zemplen-megye",
}
rep = {}
for k, u in targets.items():
    try:
        r = S.get(u, timeout=30)
        rep[k] = {"status": r.status_code, "len": len(r.text), "final": r.url}
        open(f"probe/{k}.html", "w").write(r.text)
    except Exception as e:
        rep[k] = {"error": str(e)}
    time.sleep(2)
json.dump(rep, open("probe/report.json", "w"), indent=1)
print(json.dumps(rep, indent=1))
