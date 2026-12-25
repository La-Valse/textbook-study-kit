# 빈 양식

새 문서는 아래 양식을 복사해서 시작한다. 파일 이름은 `Slides_Ch1.tex`, `Note_Ch1-3.tex`, `Guide.tex`처럼 붙인다.

## slides_template.tex

````latex
\documentclass[12pt,leqno]{amsart}
\input{slidestyle}
\renewcommand{\booktitle}{ECONOMETRICS}\renewcommand{\booksource}{Notes on Author, \textit{Title} (Year)}
\begin{document}
\cover{1}{Chapter Title}
\toc{1.1.\quad First Section&\pageref{a}\\1.2.\quad Second Section&\pageref{b}\\Exercises\quad/\quad Summary\quad/\quad References&\pageref{j}}
\label{a}\sub{1.1}{First Section}
Say in one plain sentence what the section is about. Then the model:
\begin{equation}\tag{1.1.1}y_i=\x_i'\bbeta+\eps_i\end{equation}
\begin{itemize}
\item One fact per line, with the equation number of the book. \hfill(1.1.2)
\end{itemize}
\begin{proposition}[Author, Prop.\ 1.1] Statement.\end{proposition}
\begin{pff} Short proof.\end{pff}
\why One or two sentences on why the result holds.
\n\head{$\star$ An empirical example}
What was computed, with which data, and the result (Author, Year):
\begin{center}\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{l|cc}
 & estimate & s.e.\\\midrule
$\hat\beta$ & 0.00 & (0.00)\\\end{tabular}\end{center}
\n\label{b}\sub{1.2}{Second Section}
Text.
\n\label{j}\sect{Exercises}
\begin{enumerate}
\item Short question.
\end{enumerate}
{\footnotesize\textit{Answers.} (1) Short answer.\par}
\n\sect{Summary}
\begin{center}\small\renewcommand{\arraystretch}{1.4}\begin{tabular}{ll}\toprule
key idea & formula\\\bottomrule\end{tabular}\end{center}
\n\refs
Author, A. (Year). ``Title.'' \textit{Journal} 1, 1--10.

\textit{Data.} Source of the data and name of the program.
\end{document}
````

## note_template.tex

````latex
\input{notestyle}
\hypersetup{pdftitle={교재명 1장 강의노트}}
\begin{document}
\noindent 이 노트는 저자, \textit{Title} (출판사, 연도)의 1장을 독학용으로 정리한 것이다. 절 번호와 수식 오른쪽의 번호는 모두 교과서의 번호이다. 이 장에서 다루는 내용을 한 문장으로 쓴다.
\setcounter{section}{0}
\section{장 제목}
\subsection{절 제목}
처음 나오는 용어는 \textbf{굵은 글씨(bold)}로 쓰고 영어를 함께 적는다.
\begin{definition}
정의의 내용.
\[ y_i=\x_i'\bbeta+\eps_i \tag{1.1.1}\]
\end{definition}
\begin{theorem}
(저자, Proposition 1.1) 정리의 내용. \hfill\textup{(1.1.2)}
\end{theorem}
\begin{pf}
증명은 단계를 건너뛰지 않되 짧게 쓴다.
\end{pf}
\begin{example}
숫자가 있는 예.
\end{example}
\begin{note}
오해하기 쉬운 점.
\end{note}
\section*{연습문제}\markboth{연습문제}{}\addcontentsline{toc}{section}{연습문제}
문제 1은 교과서의 연습문제 1.1을 바탕으로 하였다.
\begin{prob} 문제.\end{prob}
\section*{풀이}\markboth{풀이}{}\addcontentsline{toc}{section}{풀이}
\sol1 풀이.
\end{document}
````

## guide_template.tex

````latex
\input{guidestyle}
\renewcommand{\guidetitle}{교재명 학습 가이드}\hypersetup{pdftitle={교재명 학습 가이드}}
\begin{document}
\gcover{교재명 오리엔테이션}{저자, \textit{Title} (연도)\par 렉쳐노트 \totN 쪽 $\cdot$ 슬라이드 \totS 쪽과 함께 쓴다.}
\begin{center}\textbf{차례}\end{center}{\linespread{1.25}\selectfont\begin{tabular*}{\textwidth}{@{}l@{\extracolsep{\fill}}r@{}}
\toci{goal}{1.\quad 이 과정에서 얻는 것}\toci{bA}{2.\quad 묶음별 안내}\toci{idx}{3.\quad 페이지 찾아보기}
\end{tabular*}\par}
\n\sect{goal}{1. 이 과정에서 얻는 것}
\begin{itemize}
\item 끝나면 할 수 있는 일.
\end{itemize}
\n\blk{bA}{묶음 1. 제목 (1장)}{한 문장의 질문}{수식 이름 (1.1.1) $\cdot$ 정리 이름 (1.2절)}{헷갈리는 점과 푸는 방법}{할 수 있는 일}{노트 \X{n1}쪽 $\cdot$ 슬라이드 1장 \X{s1}쪽부터}
\n\sect{idx}{3. 페이지 찾아보기}
\begin{center}\small\begin{tabular}{rlr}\toprule 1 & 장 제목 & \X{s1}--\X{e1}\\\bottomrule\end{tabular}\end{center}
\end{document}
````
