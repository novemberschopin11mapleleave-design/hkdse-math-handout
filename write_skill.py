---
name: hkdse-math-handout
description: Build printable HKDSE mathematics handouts from public notes/formulas and a question bank. Use this whenever the user asks for 数学讲义, DSE Maths notes, theorem/formula notes, 2D/3D trigonometry notes, practice-page plus answer-page layouts, or says "像这份数学笔记这样". It rewrites explanations into theorem + formula + diagram cards, tags every section 2D or 3D, adds a TOC, puts one question on a blank practice page, then gives a big-step/sub-step answer page and an original-answer screenshot page. Use the handwritten-note-layout skill for the black-on-white highlighter look.
---

# HKDSE Maths Handout

Build a print-ready A4 maths handout that looks like a teacher's own notes, not an AI-generated report.

## What it produces

A PDF in this order:

1. Topic title and subtitle.
2. Table of contents with page numbers.
3. Core idea, formula selection and method.
4. For each knowledge point:
   - theorem + formula + diagram on one page;
   - a blank practice page with the original question screenshot at the top centre;
   - an answer page with a big-step framework, grouped sub-steps and a purpose for each big step;
   - a separate original-answer screenshot page when an answer key was supplied.
5. Formula cheat sheet.
6. A short copyright statement on the last page.

## Non-negotiables

1. **Do not copy the website's prose.** The website is a source of facts and formulas, not a template. Rewrite each theorem into one short sentence, then put the formula immediately underneath it, in the same box.
2. **Theorem and formula stay together.** Never separate them with a paragraph, a page break, or a decorative card.
3. **Draw a diagram whenever the geometry is not obvious.** Line–plane angle, dihedral angle, pyramid height and elevation angle should each have a black-and-white figure.
4. **Tag every section 2D or 3D.** Use `[2D]`, `[3D]` or `[2D + 3D]` in the TOC, section headings, practice pages and answer pages.
5. **One question per knowledge point.** The practice page is mostly blank by design: question image at the top centre, empty space below.
6. **The answer is a separate page.** It starts with a "答题框架" box listing the big steps, then explains the same big steps with numbered sub-steps. Every big step ends with a one-line "作用".
7. **Check the answer.** Solve independently, then compare with the supplied answer key. Keep the better framework; do not blindly copy the key.
8. **Append the original answer screenshot.** Put it on its own page after your solution, labelled "题库原答案". Add "已核对：数值与上面答案一致" only when it is true.
9. **Use the handwritten-note-layout style.** White paper, black text, at most three highlighter colours, thin rules, no cover, no cards, no shadows, no icons. If the `handwritten-note-layout` skill is available, follow it; otherwise use `assets/layout.css`.
10. **No AI/coach framing.** The handout must not contain "AI 指导", "AI 写作教练", "教练", "Coach", "Teacher's Edition" or first-person tutor lines.
11. **Do not add a source inventory table.** Put only a short copyright statement on the last page. Attribution instructions belong in the README, not in every handout.

## Input contract

Ask for, or extract from the conversation:

- topic/title, for example 三角函数的应用;
- scope: 2D, 3D, or both;
- public website notes/formulas (URL or text);
- question bank (PDF, images, or question IDs);
- answer key (optional but preferred);
- teacher's own ideas, framework and emphasis.

If a question bank or answer key is missing, still build the theory pages and leave practice-page placeholders; do not invent questions.

If the user supplies more than one topic, make one handout per topic. Do not merge unrelated chapters into a single PDF unless asked.

## Workflow

### 1. Inventory

List the knowledge points and the question that will practise each one. A knowledge point without a matching question is allowed only if the user says so; otherwise choose the closest question from the bank and say why.

Do not write the inventory into the PDF. It is working material.

### 2. Rewrite the theorem cards

For each knowledge point, use:

```
<h3>定理名称</h3>
<p>一句能讲清楚的话。</p>
<div class="formula">公式</div>
<div class="fig">图</div>
```

If a theorem is only a tool, put it in a `.tool` box beside the main theorem instead of giving it its own section.

SOH-CAH-TOA is a teaching tool: explain it in the body with a labelled right triangle and a 3-4-5 example. Never use `SOH-CAH-TOA` as a section title.

### 3. Build the TOC

Use a two-pass render:

1. Render with fixed-width page-number placeholders.
2. Read each section heading's page with PyMuPDF.
3. Replace the placeholders and render again.
4. Re-read the final PDF and correct any page-number drift.

The TOC must use real page numbers, not "see below".

### 4. Add 2D/3D tags

Use short badges next to titles:

- `[2D]`: right-triangle trig, sine rule, cosine rule, area formula.
- `[3D]`: line–plane angle, dihedral angle, pyramid height, elevation/depression, 3D measurement.
- `[2D + 3D]`: core idea, formula selection, method, cheat sheet.

### 5. Build the theory → practice → answer cycle

For each knowledge point:

```
theory page
practice page (question image top centre; rest blank)
answer page (framework + big steps + sub-steps + purpose)
original-answer page (only if an answer key exists)
```

Practice pages must start on a new page and end before the answer page. The blank space is intentional; do not fill it with hints or decorative boxes.

### 6. Crop the question

Crop the original question and its diagram from the question bank:

- include the question number and all sub-parts being attempted;
- keep the diagram intact;
- no answer text, no page header, no unrelated neighbouring question;
- place at the top centre, roughly 150–160 mm wide;
- leave the rest of the page blank.

### 7. Write the answer

Use this structure:

```
答题框架
大 Step 1 · ...
大 Step 2 · ...
大 Step 3 · ...

大 Step 1 · ...
Step 1.1 ...
Step 1.2 ...
作用：...

大 Step 2 · ...
...
```

Rules:

- Big steps are actions, not topics: "找垂足与投影", not "线面角".
- Each sub-step says what is found and why.
- Put the method name beside the calculation, for example "用 Pythagoras 补边", "用余弦公式求角".
- End each big step with "作用：……".
- Finish with a bold final answer and units.
- If the question has multiple sub-parts, give each its own framework or a clearly labelled framework section.

### 8. Compare with the answer key

Solve first. Then compare:

- If the values agree, keep your framework and mark the original answer page "已核对".
- If they disagree, find the first differing line, fix your work, and only then write the note.
- Never paste the original answer as your only solution. The original answer is a check, not the lesson.

### 9. Title rules

Main title:

- topic name only, e.g. `三角函数的应用`;
- not a method or acronym.

Subtitle:

- scope and level, e.g. `2D 与 3D 应用 · DSE Mathematics`.

Section titles:

- `2D 基础：直角三角形与余弦公式 [2D]`
- `3D 应用一：线面角 [3D]`
- `3D 应用二：二面角与角锥的高 [3D]`
- `3D 应用三：三角测量 [3D]`
- `附录：公式速查表 [2D + 3D]`

Practice/answer titles:

- `练习 1 · 余弦公式 [2D]`
- `答案 1 · 余弦公式 [2D]`
- `题库原答案 · 余弦公式 [2D]`

Never title a section `SOH-CAH-TOA`, `Formulas`, `Examples` or `Misc`.

### 10. Copyright statement

Put a short statement on the last page:

> 本讲义仅作教学整理、翻译、排版与讲解。公开试题、题库、公式与网站笔记的版权归原属机构或作者所有；教师个人原创的讲解、答题框架与编排归教师所有。

Do not add a source inventory table. Do not claim copyright over third-party questions or notes.

If the handout contains HKEAA questions, warn the user before public upload. Publicly visible does not mean public domain. For a public repo, replace question screenshots with question IDs, links or self-written questions unless the user has permission.

## QA before delivery

Run:

```
python scripts/render_pdf.py input.html output.pdf
python scripts/check_pdf.py output.pdf
```

Then inspect only:

- the first TOC page;
- one theory page;
- one practice page;
- one answer page;
- one original-answer page;
- the final copyright page.

Check:

- question image is complete and centred;
- no question is cut off;
- answer page is separate;
- big steps and sub-steps are grouped correctly;
- 2D/3D badges are present;
- TOC numbers match;
- no AI/coach wording;
- no source inventory table;
- no near-blank page except the intentional practice pages.

## Reference files

- `assets/layout-reference.pdf` — sanitized 17-page layout reference; no HKEAA question images.
- `assets/layout-reference.html` — reference structure.
- `assets/layout.css` — stylesheet base.
- `references/math-handout-spec.md` — exact layout values and title examples.
- `scripts/render_pdf.py` — HTML to PDF via headless Chrome.
- `scripts/check_pdf.py` — basic QA.
'''

README = r'''# HKDSE Maths Handout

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
'''

SPEC = r'''# Maths handout spec

## Page

- A4, 14–16 mm margins.
- Black text on white; no coloured page background.
- Body 9.5–10 pt; line-height 1.55–1.65.
- English formulas in Georgia/Times; Chinese in DengXian/Microsoft YaHei.
- Page number centred at the bottom.

## Highlighter

At most three:

- yellow `#ffe97a` — main title / practice title;
- green `#bfe9d8` — section title / theorem title;
- pink `#ffc9d8` — original-answer title or one key warning.

Use a lower-half gradient, not a solid block:

```css
mark.y { background: linear-gradient(transparent 48%, #ffe97a 48%); }
```

## Theorem card

```
theorem title
one-sentence statement
formula
diagram
```

No paragraph between statement and formula.

## Practice page

- starts on a new page;
- heading `练习 N · topic [2D/3D]`;
- question image at top centre, 150–160 mm wide;
- rest of page blank;
- no hints.

## Answer page

- starts on a new page;
- `答题框架` box with 3–4 big steps;
- `大 Step 1 · action` group;
- `Step 1.1`, `Step 1.2`;
- `作用：...` at the end of each big step;
- final answer in bold.

## Original answer page

- starts on a new page;
- heading `题库原答案 · topic [2D/3D]`;
- screenshot of the supplied answer;
- `已核对：数值与上面答案一致` only if true.

## Title examples

- `三角函数的应用`
- `2D 与 3D 应用 · DSE Mathematics`
- `2D 基础：直角三角形与余弦公式 [2D]`
- `3D 应用一：线面角 [3D]`
- `3D 应用二：二面角与角锥的高 [3D]`
- `附录：公式速查表 [2D + 3D]`

No acronym-only section titles. `SOH-CAH-TOA` belongs in the body, not the title.
'''
(repo/"SKILL.md").write_text(SKILL,encoding="utf-8")
(repo/"README.md").write_text(README,encoding="utf-8")
(repo/"references"/"math-handout-spec.md").write_text(SPEC,encoding="utf-8")
print("wrote math skill")
