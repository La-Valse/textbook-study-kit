# Textbook Study Kit

Give Claude a math-heavy textbook you own and get a self-study set in one plain, black-and-white style:

- **Lecture notes** in Korean (A4, Definition / Theorem / Example / Note, exercises with solutions)
- **Slides** in English (landscape handout, one file per chapter, key formulas, intuition, extra examples marked with a star)
- **Merged PDFs** with bookmarks for every chapter and section
- **A study guide** in the form of orientation slides: reading order, chapter map, common mistakes, weekly plan, page index

Equation and section numbers are always those of the book, so the same number means the same formula in every file. Ask for another language if you do not want Korean notes or English slides.

## Use

Attach the book (PDF) and ask, for example:

- "Make lecture notes and slides for Chapters 1-3 of this book."
- "이 교재 1~3장으로 렉쳐노트랑 슬라이드 만들어줘."
- "Merge everything and write the study guide."

## What is inside

The plugin holds instructions only, all in Markdown, with no programs. Claude reads the LaTeX style and templates in `skills/textbook-study-kit/references`, writes the documents in your working folder, compiles them, and checks every page.

It needs a LaTeX distribution with `kotex` and tools that turn PDF pages into images and merge PDFs. If something is missing, Claude tells you first. The plugin itself collects no data and sends nothing. Claude may search the web to check references and look for data.

## Please note

The plugin contains no textbook content. Use books you have the right to use, and check the copyright before you share notes made from them. Check references and numbers before you cite them.

## 한국어 안내

수식이 많은 교재를 독학용 자료로 바꿔 주는 스킬입니다. 교재 PDF를 올리고 "이 교재 1~3장으로 노트랑 슬라이드 만들어줘"라고 하면 한국어 렉쳐노트와 영어 슬라이드를 흑백 LaTeX 양식으로 만듭니다. 모든 장이 끝나면 병합본과 학습 가이드도 요청할 수 있습니다. 교재 내용은 들어 있지 않으며, 만든 노트를 공개하기 전에는 저작권을 확인하세요.

## License

MIT
