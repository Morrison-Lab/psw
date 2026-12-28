# Laying out teaching materials

Code

Published

Last modified: 2026-12-27 19:47:14 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Lecture notes, slides, and note sheets each need their own layout. This chapter gives the rules for dividing notes among pages and headings, for building slides, and for arranging a note sheet. The [Writing for teaching](../chapters/teaching.llms.md) chapter gives other rules for teaching materials.

# 1 Organizing a page

These rules cover when to split a page, how to open it with a list of its prerequisites, how many headings to put under one parent heading, and when a short section belongs inside its neighbor.

## 1.1 Split a page before it grows too long

A page should load and finish rendering its math in under 5 seconds, and its scroll bar should not shrink to its smallest length (Ezra, 2026-10-31). The browser typesets every formula on a page, so a page with hundreds of formulas takes seconds to finish. A page tall enough to shrink the scroll bar to its minimum leaves the reader no way to see where they are in it.

- Split a page that fails either test into several pages, one coherent topic each. The [math prerequisites](https://morrison-lab.github.io/mds/) page on measures, for example, became six pages for this reason.
- Split along the headings that already divide the page, and give each new page its own title and a short introduction.
- Redirect each moved id to its new page, so links from other pages and other sites still reach the content. Do not leave a stub section behind: a heading whose body only says where its content went adds a numbered section and a slide that teach nothing (Ezra, 2026-12-11). A note that a section moved, if readers need one while a course runs, is one sentence in a section that has content of its own, and comes out when the course ends. The `check-stub-sections` check in [`gha`](https://morrison-lab.github.io/gha/reference/check-stub-sections.html) flags a stub section a pull request adds or edits.
- Link between the new pages where one page uses a concept that another page defines.
- Do not delete anything to shorten a page: move it to the page where it belongs.

The `check-page-length` check in [`gha`](https://github.com/Morrison-Lab/gha) ([gha#1377](https://github.com/Morrison-Lab/gha/pull/1377)) warns when a pull request adds to a page that, with its includes expanded, has more than 600 math expressions or 5000 source lines. Those limits are proxies, since the check does not run a browser. It warns only on pages a pull request touches, so split a long page when you next edit it, and do not sweep the others.

Put separate topics on separate pages too, even when the page holding both is not yet too long (Ezra, 2026-11-28). A reader who comes for one topic should not have to scroll past another to find it, and a page title can name one topic precisely where it can only list two.

- Test a page by asking whether its title needs “and” to join unrelated ideas. “Measuring Error and Feature Expansion” joins a family of metrics to a modeling technique, so it is two pages.
- Keep closely related material together: a definition, its examples, and the exercises that apply it are one topic.
- When two pages already cover the same topic, keep it on one of them and link to it from the other, rather than defining it twice.

Once the material spans several pages, open each page with a list of its prerequisites (Ezra, 2026-12-03, on lds#3653): the definitions and [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) on other pages that the page uses. A reader who arrives from a search or a link can then see what to review before reading on.

- List the direct prerequisites, each linked to the div that states it, and group them by the page that holds them, in the order of the site’s sidebar.
- Fold the list in a collapsed callout, so a reader who knows the material can pass over it.
- Generate the list from the cross-references the page already makes, as lds does from its dependency graph, rather than typing it, so it stays in step with the page.

## 1.2 Keep sibling headings to about five

Aim for at most about five sibling headings under one parent heading, and split or group the headings when there are more than seven (Ezra, 2026-11-02). Sibling headings are headings of the same level under the same parent. The top-level headings of a page or book chapter count as siblings under the page.

A reader who scans a list of headings holds the whole list in mind while choosing among them. Miller’s [“magical number seven, plus or minus two”](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two) is the classic estimate of how many items a person can hold at once. Cowan’s [reconsideration](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/magical-number-4-in-shortterm-memory-a-reconsideration-of-mental-storage-capacity/44023F1147D4A1D44BDC0AD226838496) puts the capacity nearer four chunks. Those estimates concern memory, and a reader can look at a table of contents again, so the limit is a guideline and not a hard rule. Aim for five so that the guideline still holds when a few headings are added later.

- Group related sibling headings under a new parent heading that names what they share.
- Split a page with too many top-level headings into several pages, as in [Split a page before it grows too long](#split-a-page-before-it-grows-too-long).
- Leave a list of parallel parts, such as one heading per lab or per week, alone when the parts have no natural grouping, and say in the introduction how many there are.
- Do not delete a heading to meet the guideline: move its content under the heading it belongs to.

The `check-heading-siblings` check in [`gha`](https://github.com/Morrison-Lab/gha) ([gha#1390](https://github.com/Morrison-Lab/gha/pull/1390)) warns when a pull request adds a heading to a group of more than seven siblings. It warns only on pages a pull request touches, so regroup a page when you next edit it, and do not sweep the others.

## 1.3 Fold a one-paragraph section into its neighbor

Give a heading to a point that can stand alone, and fold a section of a single short paragraph into the section it qualifies or follows (Ezra, 2026-11-02). A heading that opens a one-paragraph section adds an entry to the list of headings and gives the reader nothing to find there. This is a guideline, not a minimum length: a definition, a distinct step or a named result can be short.

- Merge a caveat into the section it qualifies. If it qualifies a whole list, put it in the closing section on how to use the list.
- Use a callout for an aside to one nearby claim.
- Use a footnote for a minor qualification.
- If a point is one of several parallel points, make it an item in the parent’s list.
- Do not delete the content: move it to the section it belongs to.

# 2 Structure slides for the reader

- Check the rendered slides, not only the web page. Slides need the same boxes and colors on theorem-type and callout divs that the web page has, so a reader can see where a definition ends and the commentary begins.
- Put a list of three or more phrases in a bullet list, as [Put lists in bullet points](../chapters/conciseness.llms.md#put-lists-in-bullet-points) describes.
- Show every proof on the slides. Do not wrap a proof in `{.content-hidden when-format="revealjs"}`. Remove an existing wrapper from a proof when you edit the file for another reason, and do not sweep the others (Ezra, 2026-10-29).
- Put each named example in an `#exm-` div.
- Put on a slide only what you want the audience to look at. Put an example in an `#exm-` div and short commentary in a `#rem-` div, because a `::: notes` div is plain text without a box on the web page.
- Put a long paragraph of commentary in a remark that is also speaker notes: `::: {#rem-name .remark .notes}`. Reveal.js shows it only in speaker view, so the audience does not have to read it, and the web page shows it as a boxed remark. Readers who did not attend the lecture use the web page, so nothing is lost, and nothing is said twice. Give a long paragraph a separate short `#rem-` div only when the slide needs a takeaway to look at.
- Add structure only where content has a shape. Do not put a heading over a single item, or over the same topic as the heading just before it.
- Aim to fit each slide on one screen, even when the deck sets `scrollable: true` (Ezra, 2026-12-15), but do not force it (Ezra, 2026-12-19). The audience sees one screen at a time, and a slide that scrolls hides its lower half while the speaker talks about the upper half. Change a long slide only where the change makes the slide better in its own right: a slide break at a natural seam between two blocks, a figure that reads as well at a smaller size, or a long paragraph that belongs in a speaker-notes remark. None of these comes first. Do not shrink a figure, cut prose, or add several slide breaks only to make a slide fit. A slide that scrolls is better than a slide whose content got worse.
  - **Writer:** after adding content to a page, look at each of its slides in the rendered deck. Where one runs past the bottom of the screen, make a change of the kind above if one suits the content. Otherwise leave the slide long and say why in the pull request’s description.
  - **Reviewer:** flag a slide that scrolls in the rendered deck of a page the pull request changed only when you can name a change of the kind above that keeps its content whole. Accept a long slide whose pull request’s description says why it stays long. As of 2026-12-16, gha’s `check-slide-overflow` check, proposed in [gha#2478](https://github.com/Morrison-Lab/gha/pull/2478), is to measure each slide of the rendered decks in a headless browser and report the ones taller than the screen.
- Keep a deck’s text at the default size of its theme, or larger (Ezra, 2026-10-02). Small text is hard to read from the back of the room, and it leaves most of a short slide empty. Do not shrink the text to make a dense slide fit. Make one of the changes in the bullet above on fitting one screen, or leave the slide long. In Quarto, the [`smaller` option](https://quarto.org/docs/reference/formats/presentations/revealjs.html#slide-content) shrinks the body text of every slide in a deck to 70% of its usual size, even on slides that had room to spare (measured with Quarto 1.11.10 on 2026-12-27). Do not set `smaller: true` for a deck, and do not give one slide the `.smaller` class, which shrinks that slide’s text by the same amount. Do not lower the base font size in a custom theme either. Text that the theme itself sets smaller, such as a figure caption or a callout, can stay as it is. The text inside a figure follows the figure’s size, which the bullet above on fitting one screen covers. Before and after you change a deck’s text size, look at every slide of the rendered deck, in a light palette and a dark one. Look for short slides that are mostly empty, and for long solutions, figures, and code that run past the bottom of the screen. Count the slides that scroll, and compare the two counts.
- Keep body text off section and title slides. Reveal.js centers those slides vertically and does not scroll them, so long text is clipped at the top and bottom of the screen (observed in lecture slides rendered with Quarto). Put a slide break after the heading and move the text onto content slides.

# 3 Arranging a note sheet

These rules cover what one row of a note sheet or another reference table holds, the order of a note sheet’s sections and rows, when to name an object and use its symbol, and the space around the tables.

## 3.1 Give each concept in a note sheet its own row

A note sheet is a reference table of formulas with brief labels and no prose. This is one case of [building every unit from smaller atomic units](../chapters/note-units.llms.md#build-every-unit-from-smaller-atomic-units). Give each concept its own row. A row holds one formula and one short label.

- Never put two definitions in one row.
- Never merge rows to save space. Find the room another way, such as a smaller table font or a second table beside the first.
- Never put notation or assumptions inside a label. Give each assumption its own row, and state the notation once in its own row.
- Write each formula in its most compact form, built from pieces that have their own rows (see [Making expressions concise](../chapters/notation.llms.md#making-expressions-concise)).

The same rule applies to every other reference table, such as a table of notation.

> **NOTE:**
>
> **Example 1 (Splitting a merged row)**  
>
> > ❌ Row: `Dot product, sample mean`, with both formulas in one cell.
> >
> > ✅ Rows: `Dot product` with its formula, then `Sample mean` with its formula.
>
> The ❌ row makes the reader find where one concept ends and the next begins. The ✅ rows let the reader find one formula by one label.

## 3.2 Order a note sheet from complex sections to atomic rows

A note sheet’s sections and its rows run in opposite directions (Ezra, 2026-11-12):

- **Sections:** put the most complex material first and the most atomic last. Follow, roughly, the order of the notes sites and of the chapters within each, read in reverse: course topics before statistics, then probability, then mathematics. A short table of constants, such as values of logarithms, goes last.
- **Rows within a table:** put the most atomic row first, so each row uses only notation that a row above it defines.
- **Symbols:** name a compound object once from its parts, then write its short symbol in every later row. For example, define the design matrix from the design function once, and write the design matrix alone in the predictions and the normal equations.
- **Layout:** leave no blank space inside the sheet. Do not force a page break; let the sections flow, and keep only a guard that stops a section label from sitting alone at the foot of a page. Leftover space then falls at the end of the sheet.
- **Labels:** put each table’s label closer to its own table than to the table above it.

Atomic rows come first within a table because a reader scans a table from the top, and a row that uses a symbol defined below it sends the reader down the table to find it.

> **NOTE:**
>
> **Example 2 (Reordering a gradient descent table)**  
>
> > ❌ Rows: `Gradient descent update`, `Step size`, `Gradient`, `Power rule`.
> >
> > ✅ Rows: `Power rule`, `Gradient`, `Step size`, `Gradient descent update`.
>
> The ❌ table opens with an update rule that uses the step size and the gradient, which only the rows below it define. In the ✅ table, every row uses only the rows above it.

Back to top
