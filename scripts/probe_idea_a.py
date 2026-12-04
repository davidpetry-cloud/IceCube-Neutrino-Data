"""Test script for idea A (docs/idea-a-design.md): counts near NGC 1068 and TXS 0506+056 against 1,000 seeded shuffled skies.
Run: .venv/bin/python -I scripts/probe_idea_a.py <cache-dir>  (caches the events as ev.npz there; keep it outside git)
"""
import numpy as np, pathlib, sys, time
ROOT=pathlib.Path.home()/'Projects/icecube-neutrinos'
cache=pathlib.Path(sys.argv[1])/'ev.npz'
if cache.exists():
    z=np.load(cache); E,ERR,RA,DEC=z['E'],z['err'],z['ra'],z['dec']
else:
    a=np.vstack([np.loadtxt(f,comments='#') for f in sorted((ROOT/'data/raw/IceTracks-DR2/events').glob('*.csv'))])
    E,ERR,RA,DEC=a[:,4],a[:,5],a[:,6],a[:,7]; np.savez(cache,E=E,err=ERR,ra=RA,dec=DEC)
N=len(RA); print('events',N)
rng=np.random.default_rng(20261204)
def unit(ra,dec):
    r,d=np.radians(ra),np.radians(dec); return np.stack([np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)],-1)
def near(ra,dec,src,rad):
    s=unit(*src); return (unit(ra,dec)@s)>np.cos(np.radians(rad))
SRC={'NGC 1068':(40.67,-0.01),'TXS 0506+056':(77.36,5.69)}
for cut in [None,4.0,4.5,5.0]:
    m=np.ones(N,bool) if cut is None else E>=cut
    ra,dec=RA[m],DEC[m]
    for name,src in SRC.items():
        for rad in [1.0,2.0]:
            obs=near(ra,dec,src,rad).sum()
            # only events in the declination band matter for scrambles
            band=np.abs(dec-src[1])<=rad+0.01
            sc=np.array([near(rng.uniform(0,360,band.sum()),dec[band],src,rad).sum() for _ in range(1000)])
            p=(sc>=obs).mean()
            print(f'cut={cut} {name} r={rad}: real {obs}, shuffled mean {sc.mean():.1f} sd {sc.std():.1f}, p={p:.3f}')
