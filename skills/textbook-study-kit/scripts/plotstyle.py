"""Black-and-white matplotlib style that matches the LaTeX text. from plotstyle import *; f,ax=panels(1,2); ...; save(f,"name") -> fig/name.pdf"""
import os,matplotlib; matplotlib.use("pdf"); import matplotlib.pyplot as plt
plt.rcParams.update({"text.usetex":True,"font.family":"serif","font.size":9,"axes.spines.top":False,"axes.spines.right":False,
 "axes.titlesize":9,"axes.linewidth":.6,"xtick.major.width":.5,"ytick.major.width":.5,"xtick.major.size":2.5,"ytick.major.size":2.5,
 "legend.frameon":False,"legend.fontsize":8,"lines.linewidth":1.0,"axes.prop_cycle":plt.cycler(color=["black"])})
def panels(r=1,c=1,w=5.2,h=1.9,**k): return plt.subplots(r,c,figsize=(w,h),constrained_layout=True,**k)
def save(f,n): os.makedirs("fig",exist_ok=True); f.savefig(f"fig/{n}.pdf",bbox_inches="tight",pad_inches=.03); plt.close(f)
