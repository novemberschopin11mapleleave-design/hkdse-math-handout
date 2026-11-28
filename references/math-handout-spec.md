# Maths handout spec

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
