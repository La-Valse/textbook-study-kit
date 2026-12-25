"""merge.py config.json : merge slide files and note files into one PDF each, with bookmarks and working contents links; write pageidx.tex.
config = {"slides":[["1","Chapter title","Slides_Ch1.pdf"],...], "notes":[["1","1~3장 강의노트","Note_Ch1-3.pdf"],...],
          "slides_out":"Slides_All.pdf","notes_out":"LectureNote_All.pdf","slides_title":"...","notes_title":"..."}
The first entry of each row is the key used in the guide: \\X{s1}, \\X{n1}. Needs pymupdf; ghostscript shrinks the notes if present."""
import json,os,shutil,subprocess,sys,warnings; warnings.filterwarnings("ignore")
import pymupdf as fitz
C=json.load(open(sys.argv[1],encoding="utf-8")); idx={}
def go(out,page,rect,to): out[page].insert_link({"kind":fitz.LINK_GOTO,"from":fitz.Rect(rect),"page":to,"to":fitz.Point(0,0)})
def slides():
    out=fitz.open(); T=[]
    for key,title,fn in C["slides"]:
        s=fitz.open(fn); b=len(out); out.insert_pdf(s,links=False,annots=False); idx["s"+key]=(b+1,len(s)); T.append([1,f"{key}. {title}",b+1]); rows={}
        for w in s[1].get_text("words"): rows.setdefault(round(w[3]/3),[]).append(w)      # page 2 = contents; printed page k is PDF page k+1
        for y in sorted(rows):
            R=sorted(rows[y]); ws=[w[4] for w in R]
            if len(ws)>1 and ws[-1].isdigit() and 1<int(ws[-1])<len(s): k=int(ws[-1]); T.append([2," ".join(ws[:-1]).replace("⋆","*"),b+1+k]); go(out,b+1,(min(r[0] for r in R),min(r[1] for r in R),max(r[2] for r in R),max(r[3] for r in R)),b+k)
    out.set_toc(T); out.set_metadata({"title":C.get("slides_title","Slides")}); out.save(C["slides_out"],garbage=4,deflate=True); print(C["slides_out"],len(out),"pages")
def notes():
    out=fitz.open(); T=[]
    for key,title,fn in C["notes"]:
        s=fitz.open(fn); b=len(out); toc=s.get_toc(); out.insert_pdf(s,links=False,annots=False); idx["n"+key]=(b+1,len(s)); T.append([1,title,b+1]); T+=[[l+1,t,p+b] for l,t,p in toc if p>0]
    out.set_toc(T); out.set_metadata({"title":C.get("notes_title","강의노트")}); o=C["notes_out"]; t=o+".tmp.pdf"; out.save(t,garbage=4,deflate=True); n=len(out)
    if shutil.which("gs") and subprocess.run(["gs","-q","-dNOPAUSE","-dBATCH","-sDEVICE=pdfwrite","-dCompatibilityLevel=1.6","-dPDFSETTINGS=/prepress","-dAutoRotatePages=/None","-o",o,t]).returncode==0: os.remove(t)
    else: os.replace(t,o)
    print(o,n,"pages")
if C.get("slides"): slides()
if C.get("notes"): notes()
d=lambda k,v: "\\expandafter\\def\\csname %s\\endcsname{%s}"%(k,v)
with open("pageidx.tex","w") as w:
    for k,(a,n) in idx.items(): q=k[1:]; w.write((d("s"+q,a)+d("e"+q,a+n-1)+d("c"+q,n) if k[0]=="s" else d("n"+q,f"{a}--{a+n-1}")+d("nc"+q,n))+"\n")
    w.write("\\def\\totS{%d}\\def\\totN{%d}\n"%(sum(v[1] for k,v in idx.items() if k[0]=="s"),sum(v[1] for k,v in idx.items() if k[0]=="n")))
