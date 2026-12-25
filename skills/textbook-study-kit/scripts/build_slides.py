"""build_slides.py Name (without .tex, run in the folder of the file) : compile slides, tighten line spacing of slides that spill over, report the rest."""
import re,subprocess,sys
n=sys.argv[1]; P=re.compile(r'^\\n(\[[\d.]+\])?(?![a-zA-Z])',re.M)
def comp():
    r=subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error',n+'.tex'],capture_output=True)
    L=open(n+'.log',errors='ignore').read()
    if r.returncode or re.search(r'^!',L,re.M): i=L.find('\n!'); print(L[i:i+700]); sys.exit(1)
    return L
def spill(L):
    p=[int(x) for x in re.findall(r'SLIDE \d+ PAGE (\d+)',L)]; m=re.search(r'Output written on .*?\((\d+) page',L.replace('\n','')); p.append(int(m.group(1)))
    return [k for k in range(len(p)-1) if p[k+1]-p[k]>1],p
for step in ('1.33','1.25','1.18',None):
    L=comp(); bad,p=spill(L)
    s=open(n+'.tex').read(); ms=list(P.finditer(s))
    if not bad or step is None: break
    for k in reversed(bad):
        m=ms[k]; s=s[:m.start()]+f'\\n[{step}]'+s[m.end():]
    open(n+'.tex','w').write(s)
print(n,'slides',len(ms),'pages',p[-1],'STILL SPILLING:',[(k+1,s[ms[k].end():ms[k].end()+70].replace('\n',' ')) for k in bad],'tight:',[(m.group(1),i+1) for i,m in enumerate(ms) if m.group(1)])
for x in sorted(set(re.findall(r'(?:Overfull \\hbox \(\d+\.\d+pt too wide\)[^\n]*|.*undefined[^\n]*)',L))): print('  ',x)
