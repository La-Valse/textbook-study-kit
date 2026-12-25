# LaTeX 스타일

작업 폴더에 아래 네 파일을 제목과 같은 이름으로 저장한다. 내용은 바꾸지 않는다. 교재에만 필요한 기호는 각 문서에서 정의한다.

- `mac.tex`: 노트와 슬라이드가 함께 쓰는 수식 기호. 굵은 글씨는 벡터나 행렬이다.
- `slidestyle.tex`: 슬라이드. `mac.tex`를 불러온다.
- `notestyle.tex`: 렉쳐노트. `mac.tex`를 불러온다.
- `guidestyle.tex`: 학습 가이드. `pageidx.tex`를 불러온다(만드는 법은 build-and-check.md에 있다).

## mac.tex

````latex
% Math macros shared by the lecture notes and the slides. Bold = vector or matrix. Add book-specific macros in each document.
\newcommand{\Om}{\bm\Omega}\newcommand{\Sig}{\bm\Sigma}\newcommand{\Gam}{\bm\Gamma}\newcommand{\Phb}{\bm\Phi}\newcommand{\Psb}{\bm\Psi}\newcommand{\Pib}{\bm\Pi}\newcommand{\Lamb}{\bm\Lambda}
\newcommand{\bbeta}{\bm\beta}\newcommand{\bmu}{\bm\mu}\newcommand{\beps}{\bm\varepsilon}\newcommand{\balpha}{\bm\alpha}\newcommand{\bpi}{\bm\pi}\newcommand{\bphi}{\bm\phi}\newcommand{\blam}{\bm\lambda}\newcommand{\bdel}{\bm\delta}\newcommand{\bgam}{\bm\gamma}\newcommand{\beeta}{\bm\eta}\newcommand{\bzeta}{\bm\zeta}
\newcommand{\A}{\mathbf A}\newcommand{\B}{\mathbf B}\newcommand{\C}{\mathbf C}\newcommand{\D}{\mathbf D}\newcommand{\G}{\mathbf G}\newcommand{\Hs}{\mathbf H}\newcommand{\I}{\mathbf I}\newcommand{\K}{\mathbf K}\newcommand{\M}{\mathbf M}\newcommand{\Pm}{\mathbf P}\newcommand{\Q}{\mathbf Q}\newcommand{\Rm}{\mathbf R}\newcommand{\Sm}{\mathbf S}\newcommand{\V}{\mathbf V}\newcommand{\W}{\mathbf W}\newcommand{\X}{\mathbf X}\newcommand{\Y}{\mathbf Y}\newcommand{\Z}{\mathbf Z}
\newcommand{\ba}{\mathbf a}\newcommand{\bb}{\mathbf b}\newcommand{\bc}{\mathbf c}\newcommand{\g}{\mathbf g}\newcommand{\h}{\mathbf h}\newcommand{\bu}{\mathbf u}\newcommand{\bw}{\mathbf w}\newcommand{\x}{\mathbf x}\newcommand{\y}{\mathbf y}\newcommand{\z}{\mathbf z}\newcommand{\br}{\mathbf r}\newcommand{\zero}{\mathbf 0}
\newcommand{\Lk}{\mathcal L}\newcommand{\J}{\mathcal J}\newcommand{\Yc}{\mathcal Y}\newcommand{\tb}{\bm\theta}\newcommand{\tht}{\hat{\bm\theta}}\newcommand{\tr}{\tilde{\bm\theta}}
\newcommand{\Pj}{\hat P}\newcommand{\Eh}{\hat E}\newcommand{\MSE}{\mathrm{MSE}}
\newcommand{\pto}{\overset p\to}\newcommand{\dto}{\overset d\to}\newcommand{\Lto}{\overset L\to}\newcommand{\plim}{\operatorname*{plim}}\DeclareMathOperator{\trace}{trace}\DeclareMathOperator{\vecop}{vec}\DeclareMathOperator{\vech}{vech}\DeclareMathOperator{\diag}{diag}
\providecommand{\Cov}{\mathrm{Cov}}
````

## slidestyle.tex

````latex
% Slide style: \documentclass[12pt,leqno]{amsart} + \input{slidestyle}. Black and white handout, landscape.
% Redefine \booktitle and \booksource in each document (after \input).
\newcommand{\booktitle}{BOOK TITLE}\newcommand{\booksource}{Notes on Author, \textit{Title} (Year)}
\usepackage{amsmath,amssymb,bm,graphicx,enumitem,fancyhdr,booktabs,array}
\usepackage[T1]{fontenc}
\usepackage[paperwidth=498.9pt,paperheight=354.3pt,textwidth=396pt,textheight=292pt,hcentering,top=42pt,headsep=12pt,footskip=0pt]{geometry}
\usepackage[hidelinks]{hyperref}
\linespread{1.55}\raggedbottom\setlength{\parskip}{3pt}
\setlist{topsep=3pt,itemsep=4pt,parsep=0pt}
\setlist[itemize,1]{label=$\bullet$,leftmargin=2.4em}\setlist[itemize,2]{label=--,leftmargin=1.6em}
\setlist[enumerate,1]{label=(\arabic*),leftmargin=2.6em}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyhead[C]{\footnotesize\booktitle}\fancyhead[R]{\footnotesize\thepage}
\newtheorem{theorem}{Theorem}\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{definition}\newtheorem{definition}[theorem]{Definition}\newtheorem{example}[theorem]{Example}
\newcommand{\eps}{\varepsilon}\newcommand{\E}{E}\newcommand{\Var}{\mathrm{Var}}
\newcommand{\F}{\mathbf F}\newcommand{\T}{\mathbf T}\newcommand{\Lam}{\bm\Lambda}\newcommand{\bxi}{\bm\xi}\newcommand{\bv}{\mathbf v}
\newcommand{\pd}[2]{\frac{\partial #1}{\partial #2}}
\newcounter{slidec}\newcommand{\n}[1][1.42]{\par\newpage\stepcounter{slidec}\typeout{SLIDE \arabic{slidec} PAGE \arabic{page}}\linespread{#1}\selectfont}
\newcommand{\head}[1]{\noindent\textit{#1}\par}
\newcommand{\pic}[2]{\begin{center}\vspace{-2pt}\includegraphics[width=#1\textwidth]{fig/#2}\vspace{-4pt}\end{center}}
\newcommand{\headd}[1]{\noindent\textit{#1}}
\newcommand{\why}{\par\vspace{3pt}\noindent\textbf{Intuition.} }
\newcommand{\cover}[2]{\thispagestyle{empty}\begin{center}\vspace*{62pt}{\bfseries\booktitle}\par\vspace{16pt}{\footnotesize CHAPTER #1}\par\vspace{4pt}{\scshape #2}\par\vspace{26pt}
{\footnotesize \booksource\par Equation numbers are those of the book.}\end{center}\setcounter{page}{0}\newpage}
\newcommand{\sect}[1]{\begin{center}{\scshape #1}\end{center}}
\newcommand{\sub}[2]{\noindent #1.\ \textbf{#2.}\ }
\newcommand{\toc}[1]{\linespread{1.25}\selectfont\begin{center}{\scshape Contents}\end{center}\begin{tabular*}{\textwidth}{@{}l@{\extracolsep{\fill}}r@{}}#1\end{tabular*}\par\vspace{8pt}\noindent{\footnotesize $\star$ marks supplementary material that goes beyond the corresponding chapter of the book. Sources are listed under References.}\linespread{1.55}\selectfont\newpage}
\newcommand{\refs}{\sect{References}\footnotesize\linespread{1.15}\selectfont\setlength{\parskip}{3.5pt}\parindent=0pt\everypar{\hangindent=1.4em\hangafter=1}}
\newenvironment{pff}{\par\vspace{2pt}\noindent\textit{Proof.} }{\hfill$\square$\par}
\input{mac}
````

## notestyle.tex

````latex
% Lecture-note style (Korean, A4, black and white). The document starts with \input{notestyle}; no \documentclass line is needed.
\documentclass[10pt,a4paper,twoside]{article}
\usepackage{kotex}
\usepackage{amsmath,amssymb,amsthm,bm,graphicx,enumitem,fancyhdr,array,float}
\usepackage[a4paper,textwidth=453pt,textheight=696pt,hcentering,top=62pt,headsep=22pt]{geometry}
\usepackage[hidelinks,bookmarksnumbered,unicode,pdftitle={강의노트}]{hyperref}
\linespread{1.4}\setlength{\parskip}{0pt}\emergencystretch=2em
\setlist{topsep=2pt,itemsep=1pt,parsep=0pt}
\pagestyle{fancy}\fancyhf{}\setlength{\headheight}{14pt}
\fancyheadoffset{28pt}
\renewcommand{\sectionmark}[1]{\markboth{\thesection\ \ #1}{}}
\fancyhead[LO]{\bfseries\leftmark}\fancyhead[RO,LE]{\bfseries\thepage}
\renewcommand{\headrulewidth}{.5pt}
\theoremstyle{plain}
\newtheorem{definition}{Definition}\newtheorem{theorem}{Theorem}\newtheorem{proposition}{Proposition}
\newtheorem{example}{Example}\newtheorem{note}{Note}
\newenvironment{pf}{\par\noindent\hspace{4pt}\textbf{pf)} }{\par\vspace{4pt}}
\newcounter{prob}\newenvironment{prob}{\refstepcounter{prob}\par\vspace{5pt}\noindent\textbf{문제 \theprob.} }{\par}
\newcommand{\sol}[1]{\par\vspace{5pt}\noindent\textbf{문제 #1.} }
\newcommand{\eps}{\varepsilon}\newcommand{\E}{E}\newcommand{\Var}{\mathrm{Var}}\newcommand{\Cov}{\mathrm{Cov}}
\newcommand{\F}{\mathbf F}\newcommand{\bxi}{\bm\xi}\newcommand{\bv}{\mathbf v}\newcommand{\T}{\mathbf T}\newcommand{\Lam}{\bm\Lambda}
\newcommand{\pd}[2]{\frac{\partial #1}{\partial #2}}
\newcommand{\fig}[3]{\begin{figure}[H]\centering\includegraphics[width=#1\textwidth]{fig/#2}\caption{#3}\end{figure}}
\renewcommand{\figurename}{그림}
\allowdisplaybreaks
\input{mac}
````

## guidestyle.tex

````latex
% Study-guide style (Korean orientation slides, same look as the slides). \input{guidestyle}, then \renewcommand{\guidetitle}{...}.
% pageidx.tex is described in build-and-check.md: \X{s3},\X{e3},\X{c3} = first page, last page, number of pages of slide file 3; \X{n1},\X{nc1} = page range, number of pages of note file 1; \totS, \totN = totals.
\documentclass[12pt]{amsart}
\usepackage{kotex}
\usepackage{amsmath,amssymb,bm,enumitem,fancyhdr,booktabs,array,tikz}\usetikzlibrary{arrows.meta,positioning}
\usepackage[paperwidth=498.9pt,paperheight=354.3pt,textwidth=430pt,textheight=296pt,hcentering,top=40pt,headsep=12pt,footskip=0pt]{geometry}
\usepackage[hidelinks,unicode,bookmarksnumbered,pdftitle={학습 가이드}]{hyperref}
\linespread{1.42}\raggedbottom\setlength{\parskip}{3pt}\emergencystretch=2em\parindent=0pt
\setlist{topsep=3pt,itemsep=4pt,parsep=0pt}\setlist[itemize,1]{label=$\bullet$,leftmargin=1.7em}\setlist[enumerate,1]{label=(\arabic*),leftmargin=2.2em}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyhead[C]{\footnotesize\guidetitle}\fancyhead[R]{\footnotesize\thepage}
\newcommand{\guidetitle}{학습 가이드}
\input{pageidx}
\newcommand{\X}[1]{\csname #1\endcsname}
\newcommand{\E}{E}\newcommand{\Var}{\mathrm{Var}}\newcommand{\Cov}{\mathrm{Cov}}\newcommand{\F}{\mathbf F}\newcommand{\B}{\mathbf B}\newcommand{\D}{\mathbf D}\newcommand{\A}{\mathbf A}
\newcounter{sl}\newcommand{\n}[1][1.42]{\par\newpage\linespread{#1}\selectfont}
\newcommand{\sect}[2]{\phantomsection\label{#1}\pdfbookmark[1]{#2}{b#1}\begin{center}\textbf{#2}\end{center}\vspace{-2pt}}
\newcommand{\head}[1]{\par\textbf{#1}\par}
\newcommand{\bx}{$\square$}
\newcommand{\toci}[2]{#2&\pageref{#1}\\}
% block slide: label, title, question, results, hard spots, goal, pages
\newcommand{\blk}[7]{\phantomsection\label{#1}\pdfbookmark[2]{#2}{b#1}\begin{center}\textbf{#2}\end{center}\vspace{-3pt}{\linespread{1.4}\selectfont
\begin{tabular}{@{}>{\bfseries}p{70pt}@{\ }p{354pt}@{}}
핵심 질문 & #3\\\addlinespace[9pt]
가져갈 결과 & #4\\\addlinespace[9pt]
막히는 곳 & #5\\\addlinespace[9pt]
끝나면 & #6\\\addlinespace[9pt]
페이지 & #7\end{tabular}\par}}
\newcommand{\gcover}[2]{\thispagestyle{empty}\begin{center}\vspace*{74pt}{\bfseries #1}\par\vspace{12pt}{\footnotesize 학습 가이드}\par\vspace{34pt}{\footnotesize #2}\end{center}\setcounter{page}{0}\newpage}
````
