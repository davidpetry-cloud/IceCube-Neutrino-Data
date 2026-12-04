"""Test script for idea A: the brightest spot on the real sky against the brightest spot on 60 seeded shuffled skies (look-elsewhere).
Run after probe_idea_a.py, with the same <cache-dir>.
"""
import numpy as np, pathlib, sys
z=np.load(pathlib.Path(sys.argv[1])/'ev.npz'); RA,DEC=z['ra'],z['dec']
rng=np.random.default_rng(7)
S=0.25; nra=int(360/S); decs=np.arange(-80,80,S); ndec=len(decs)
def zmap(ra,dec):
    H,_,_=np.histogram2d(dec,ra,bins=[np.append(decs,80),np.linspace(0,360,nra+1)])
    # dec window +-1 deg
    k=int(1/S); C=np.cumsum(np.vstack([np.zeros((1,nra)),H]),0)
    rows=np.zeros_like(H)
    for i in range(ndec):
        a,b=max(0,i-k),min(ndec,i+k+1); rows[i]=C[b]-C[a]
    out=np.full_like(H,np.nan)
    for i,d in enumerate(decs+S/2):
        w=int(round(1/np.cos(np.radians(d))/S))
        r=rows[i]; ext=np.concatenate([r[-w:],r,r[:w]]); c=np.concatenate([[0],np.cumsum(ext)])
        box=c[2*w+1:]-c[:-2*w-1]
        mu=box.mean()
        out[i]=(box-mu)/np.sqrt(mu) if mu>0 else 0
    return out
real=zmap(RA,DEC)
i,j=np.unravel_index(np.nanargmax(real),real.shape)
print('real max z %.2f at dec %.2f ra %.2f'%(real[i,j],decs[i]+S/2,j*S+S/2))
# NGC1068 box z
i0=int((-0.01+80)/S); j0=int(40.67/S); print('NGC1068 box z %.2f'%real[i0,j0])
# rank NGC1068 among all boxes (independent-ish count: number of boxes above)
print('fraction of sky boxes above NGC1068 z: %.4f'%(np.nanmean(real>=real[i0,j0])))
mx=[]
for t in range(60):
    mx.append(np.nanmax(zmap(rng.uniform(0,360,len(RA)),DEC)))
mx=np.array(mx); print('shuffled max z: mean %.2f min %.2f max %.2f'%(mx.mean(),mx.min(),mx.max()))
print('shuffled skies whose max beats NGC1068 box: %d/60'%(mx>=real[i0,j0]).sum())
print('shuffled skies whose max beats real max: %d/60'%(mx>=real[i,j]).sum())
