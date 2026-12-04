"""Download the CC0 IceCube files this project uses, by hand only (never on a schedule).

  .venv/bin/python -I scripts/pull_data.py

What it fetches, from Harvard Dataverse (no account needed), into data/raw/ (kept out of git):
  - IceTracks-DR2 (doi:10.7910/DVN/MMIIZA): the 14 season event files and 14 uptime lists,
    in their original CSV form. Not the smearing matrices (about 3.4 GB; not needed here).
  - IceCat-1 (doi:10.7910/DVN/SCRUCD): the alert-track table.
Every file is checked against the MD5 checksum Dataverse publishes, and the dataset version
and license are written to data/raw/SOURCES.json so the page can say exactly what it used.
Uses only the standard library. Sends a plain client name, nothing about the person running it.
"""
import hashlib
import json
import pathlib
import sys
import urllib.request

API = "https://dataverse.harvard.edu/api"
UA = {"User-Agent": "icecube-neutrinos-learning-prototype/0.1 (by-hand data pull)"}
ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

DATASETS = {
    "IceTracks-DR2": ("doi:10.7910/DVN/MMIIZA", lambda f: f.get("directoryLabel") in ("events", "uptime")),
    "IceCat-1": ("doi:10.7910/DVN/SCRUCD", lambda f: f["dataFile"]["filename"].startswith("IceCube_Gold_Bronze_Tracks.")),
}


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def download(file_id, dest, md5):
    if dest.exists() and hashlib.md5(dest.read_bytes()).hexdigest() == md5:
        return "kept"
    url = f"{API}/access/datafile/{file_id}?format=original"
    h = hashlib.md5()
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r, open(tmp, "wb") as out:
        while chunk := r.read(1 << 20):
            h.update(chunk)
            out.write(chunk)
    if md5 and h.hexdigest() != md5:
        tmp.unlink()
        raise SystemExit(f"checksum mismatch for {dest.name}; nothing kept")
    tmp.rename(dest)
    return "downloaded"


def main():
    sources = {}
    for name, (pid, keep) in DATASETS.items():
        meta = get_json(f"{API}/datasets/:persistentId/?persistentId={pid}")["data"]
        v = meta["latestVersion"]
        sources[name] = {
            "doi": pid.removeprefix("doi:"),
            "version": f'{v["versionNumber"]}.{v["versionMinorNumber"]}',
            "released": v.get("releaseTime"),
            "license": (v.get("license") or {}).get("name"),
            "files": [],
        }
        for f in v["files"]:
            if not keep(f):
                continue
            df = f["dataFile"]
            folder = RAW / name / (f.get("directoryLabel") or "")
            folder.mkdir(parents=True, exist_ok=True)
            fname = df.get("originalFileName") or df["filename"]
            md5 = (df.get("checksum") or {}).get("value") if (df.get("checksum") or {}).get("type") == "MD5" else df.get("md5")
            # Dataverse checksums describe the original upload, which is what ?format=original returns
            status = download(df["id"], folder / fname, md5)
            sources[name]["files"].append({"path": str((folder / fname).relative_to(RAW)), "id": df["id"], "md5": md5})
            print(f"{status:10} {name}/{f.get('directoryLabel') or ''}/{fname}")
    (RAW / "SOURCES.json").write_text(json.dumps(sources, indent=2))
    print("wrote", RAW / "SOURCES.json")


if __name__ == "__main__":
    sys.exit(main())
