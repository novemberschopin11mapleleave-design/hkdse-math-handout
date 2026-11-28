# HKDSE Maths Handout

Build a printable HKDSE mathematics handout from public notes/formulas and a question bank.

The output is a teacher-style A4 PDF: theorem + formula + diagram, one practice page per knowledge point, a separate answer page with a big-step framework, and an optional original-answer screenshot page for comparison.

![Preview](assets/preview-1.png)

## What it does

- Rewrites website prose into short theorem cards.
- Keeps every theorem next to its formula.
- Draws the diagrams that matter.
- Tags every section `[2D]`, `[3D]` or `[2D + 3D]`.
- Adds a TOC with real page numbers.
- Puts one question at the top centre of a blank practice page.
- Writes the answer as big steps → sub-steps → purpose.
- Appends the original answer screenshot and a checked note.
- Uses a black-on-white highlighter layout, not a colourful dashboard.

## Install

Download `hkdse-math-handout.skill`, unzip it, and put the `hkdse-math-handout` folder in your skills directory.

## Use

Give the skill:

- topic and scope (2D / 3D / both);
- public notes or formulas;
- question bank;
- answer key if available;
- your own framework or emphasis.

Example:

> 用这份题库和网站笔记做一份“三角函数的应用”讲义。定理和公式贴在一起，每个知识点配一题，练习页只放原题，答案另开一页，先给大步骤再拆小步骤。2D/3D 要标出来，最后附题库原答案截图。

## Design

The layout follows the `handwritten-note-layout` skill:

- white A4, black text;
- at most three highlighter colours;
- thin rules, no cards/shadows/icons;
- no cover, no table of contents page dressed as a cover;
- no AI/coach wording.

## Files

```text
hkdse-math-handout/
├── SKILL.md
├── README.md
├── LICENSE
├── assets/
│   ├── layout-reference.pdf
│   ├── layout-reference.html
│   ├── layout.css
│   └── preview-1.png
├── references/
│   └── math-handout-spec.md
└── scripts/
    ├── render_pdf.py
    └── check_pdf.py
```

## Copyright and source material

This skill does not add a source inventory table to the handout. Put only a short copyright statement on the last page.

If you use someone else's notes, formulas, questions or answer key, credit them in your **README or a separate source document**. Do not imply that the handout owns their copyright.

Publicly visible does not mean public domain. HKEAA past papers and question banks remain HKEAA's copyright. Before publishing a handout containing question screenshots, confirm permission or replace the screenshots with question IDs, links or self-written questions.

The bundled `layout-reference.pdf` is sanitized: it contains layout examples, not HKEAA question screenshots.

## License

MIT for the skill code and layout. Third-party content keeps its own copyright.
