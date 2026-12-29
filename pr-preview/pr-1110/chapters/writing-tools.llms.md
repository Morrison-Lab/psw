# Choosing writing tools

Code

Published

Last modified: 2026-12-29 04:12:51 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

A paper can be written in a word processor, in LaTeX, in Quarto, or in a notebook. Each tool suits some jobs better than others. This chapter compares the tools by the jobs that a scientific document needs done. It then covers reference managers, which work beside any of them. The facts about each program are as of December 2026.

# 1 Start from what the document needs

Answer three questions before you pick a tool:

- **What does the journal accept?** Read its author instructions first. For example, [PLOS One](https://journals.plos.org/plosone/s/submission-guidelines) takes a Word file or a PDF made from LaTeX, and asks for the LaTeX source file after the paper is accepted.
- **What do your coauthors use?** A coauthor who cannot open or edit the draft cannot revise it.
- **Do the numbers come from code?** A document with many computed numbers, tables, and figures needs a tool that can run the code.

When the answers conflict, let the journal and the coauthors decide the format of the file that they receive. You can still write in another tool that produces that format.

# 2 Compare the tools by job

[Table 1](#tbl-writing-tools) lists the common tools.

| Tool | Suits | Drawbacks |
|----|----|----|
| [Quarto](https://quarto.org/), written in Markdown | A document with computed results, or one that needs several output formats | Coauthors must edit plain text, and layout is set through options |
| [LaTeX](https://www.latex-project.org/) | Heavy mathematics, or a journal that supplies a LaTeX template | Coauthors must learn its commands, and it does not run analysis code by itself |
| [Microsoft Word](https://support.microsoft.com/en-us/word) | Coauthors who comment and track changes, or a journal that asks for a Word file | Numbers are usually pasted in by hand, so they can go stale |
| [LibreOffice](https://www.libreoffice.org/) Writer | The same jobs as Word, with free software | Complex Word files can change when it opens or saves them |
| [Google Docs](https://support.google.com/docs) | Several people drafting text at the same time | Less control over the layout of a finished paper |
| [Jupyter notebook](https://jupyter.org/) | Exploring data, with the code beside its output | Cells can run out of order, and the file is hard to compare between versions |

Table 1: Common writing tools, the documents that each suits, and the drawbacks of each

Two more programs do the same jobs as tools in the table:

- [Overleaf](https://www.overleaf.com/) is a website where coauthors edit the same LaTeX project.
- [Apache OpenOffice](https://www.openoffice.org/) does the same jobs as LibreOffice. Choose LibreOffice of the two: Apache’s own [July 2026 board minutes](https://apache.org/foundation/records/minutes/2026/board_minutes_2026_07_15.txt) rate the health of the OpenOffice project “red”, because several security issues had been open for more than 365 days. The minutes add that the issues are not severe enough to stop distributing the program.

When nothing else decides the choice, use Quarto for a document with computed results. For any other document, use the word processor that your coauthors already have.

# 3 Let code write the numbers

A number that you paste into a draft stays the same after the data change. Enter the number as inline code instead, in a tool that runs the code while it builds the document. The number then changes with the data. The [Format each number](../chapters/reporting-statistics.llms.md#format-each-number) section asks for code to write every number that comes from an analysis, and the [Check the words around a computed number](../chapters/reporting-statistics.llms.md#words-around-numbers) section covers the typed words beside such a number.

Quarto runs code in R, Python, Julia, and Observable JavaScript, and one source file can produce HTML, PDF, and Word output. It also has [templates for some journals](https://quarto.org/docs/journals/). If the project stores its output with Quarto’s `freeze` or `cache` option, Quarto does not notice a change in the data alone. [Force a new run](https://quarto.org/docs/projects/code-execution.html) before you submit.

A Jupyter notebook also keeps code and output together, but it saves whatever each cell printed last. You can edit a cell without running it again, or run the cells out of order. The saved output can then disagree with the code in the same cell. In a study of notebooks shared on GitHub, the authors made 863,878 attempts to run a notebook that stated its Python version and cell order. Only 24% of the attempts finished without an error, and 4% gave the same results as the saved ones ([Pimentel et al. 2019](#ref-pimentel2019notebooks)).

Before you share a notebook or copy a number from it:

1.  Restart the kernel, which clears every stored variable.
2.  Run all the cells from top to bottom.
3.  Check that the results still match your text.

Quarto can also turn a notebook into a paper. By default it [does not run the cells](https://quarto.org/docs/tools/jupyter-lab.html) of an `.ipynb` file, so add the `--execute` flag to `quarto render`.

# 4 Keep one copy that everyone edits

## 4.1 Share one copy of the draft

Keep one copy of the draft that holds the current text, and tell every coauthor which copy it is. When two people edit copies that they got by email, someone must combine the changes by hand, and edits can get lost.

Pick the way of sharing that fits the tool:

- **Word**: store the file in OneDrive or SharePoint, where [several people can edit it at once](https://support.microsoft.com/en-us/word/training/collaborate-on-word-documents-with-real-time-co-authoring), and turn on [Track Changes](https://support.microsoft.com/en-us/word/training/track-changes-in-word).
- **Google Docs**: ask coauthors to use [suggesting mode](https://support.google.com/docs/answer/6033474), so that you can accept or reject each edit.
- **LaTeX**: share an Overleaf project. Check [Overleaf’s current plans](https://www.overleaf.com/user/subscription/plans) first, since the number of coauthors and the [track changes](https://docs.overleaf.com/collaborating/track-changes) feature depend on the project owner’s plan.
- **Quarto or LaTeX files on your own computer**: keep them in a Git repository. Each coauthor works on a separate copy, and Git combines the changes. Review each change as a pull request.

Some coauthors will want a Word file of a Quarto paper. Send them the Word output for comments, and make each change that you accept in the Quarto source. Never edit the output itself: the next build overwrites it, as the [Rendering and layout in Quarto](../chapters/manuscript-submission.llms.md#rendering-and-layout-in-quarto) section says.

## 4.2 Start each sentence on its own source line

A Quarto, LaTeX, or Markdown source file is plain text that Git compares one line at a time. If each paragraph is one long line, a change to one word marks the whole paragraph as changed. Coauthors then cannot see which sentence changed, and two coauthors who edit different sentences of the same paragraph get a conflict that Git cannot settle by itself.

Start every sentence on its own source line, and break a long sentence at a clause boundary, such as after a comma or before “because” or “which”. These breaks are called [semantic line breaks](https://sembr.org/). Quarto, Markdown, and LaTeX join the lines of a paragraph, so the output looks the same as before. A blank line still starts a new paragraph.

> **NOTE:**
>
> **Example 1 (One edited word in a paragraph)**  
>
> Suppose that a coauthor changes “significant” to “statistically significant” in the second sentence. With one line per paragraph, the comparison shows the whole paragraph twice, once removed and once added:
>
>     - The trial enrolled 120 patients. The difference was significant, and the effect was larger in older patients.
>     + The trial enrolled 120 patients. The difference was statistically significant, and the effect was larger in older patients.
>
> With one sentence per line, and a break before the long sentence’s second clause, the comparison shows only the changed line:
>
>       The trial enrolled 120 patients.
>     - The difference was significant,
>     + The difference was statistically significant,
>       and the effect was larger in older patients.

Three habits keep the breaks in place:

- **Do not refill a paragraph.** A command that rewraps text at a fixed width, such as an editor’s “reflow paragraph”, joins your breaks. It also changes every line of the paragraph. Turn off automatic wrapping for source files, or let the editor wrap lines on screen only.
- **Do not break after an abbreviation.** A period in “Fig. 1” or “e.g.” does not end a sentence, so keep the text that follows it on the same line.
- **Break inside a long sentence only at a clause.** A break in the middle of a phrase, such as between an article and its noun, makes the lines harder to read and no easier to compare.

A word processor has no source lines to compare, so the rule applies only to plain-text sources. Word and Google Docs already show each change as a tracked edit or a suggestion.

# 5 Test every conversion early

Moving a document between tools can change it. Equations, tables, figures, cross-references, citations, and tracked changes are the parts to check. LibreOffice’s help says that [converted Word files need some manual reformatting](https://help.libreoffice.org/latest/en-US/text/shared/guide/ms_import_export_limitations.html), and it lists revision marks, tables, and frames among the parts that cause trouble.

Test the whole route in the first week of writing:

1.  Make a one-page draft with an equation, a table, a figure, a cross-reference, a citation, and a tracked change.
2.  Convert the draft to the format that the journal or a coauthor needs.
3.  Open the converted file in the program that the journal or the coauthor uses.
4.  Check each of those parts.

A problem is easier to find on one page than in a finished paper, and you still have time to pick another route.

# 6 Keep references in a reference manager

A reference manager stores the details of each source once. It then writes the citations and the reference list in the style that you choose. Typing references by hand means retyping all of them when you submit to a journal with another style.

- [Zotero](https://www.zotero.org/) is free and open source. It has [plugins for Word, LibreOffice, and Google Docs](https://www.zotero.org/support/word_processor_integration), and it exports BibTeX files. It also [warns you about retracted papers](https://www.zotero.org/blog/retracted-item-notifications/) in your library, if they have a DOI or a PubMed ID.
- Mendeley is made by the publisher Elsevier and has a free plan. Its [citation add-in](https://www.elsevier.support/mendeley/answer/how-do-i-insert-citations-into-my-document-using-mendeley) works in Word. It exports BibTeX files too, but [it does not keep an exported file up to date](https://www.elsevier.support/mendeley/news/how-do-i-migrate-from-the-original-mendeley-desktop-to-mendeley-reference-manager).
- [BibTeX](https://ctan.org/pkg/bibtex) is a different kind of tool. It is a program that formats references for LaTeX, and its `.bib` file is a plain-text list of sources. Quarto [reads the same file](https://quarto.org/docs/authoring/citations.html).

The tools work together: collect sources in Zotero or Mendeley, and export a `.bib` file for a Quarto or LaTeX paper. When nothing else decides the choice, choose Zotero, since it has plugins for the three word processors in [Table 1](#tbl-writing-tools) and exports `.bib` files for the other tools. Its [Better BibTeX](https://retorque.re/zotero-better-bibtex/exporting/auto/) add-on can export the `.bib` file again each time that your library changes.

Follow four rules with any reference manager:

- **Insert every citation through the manager or the `.bib` file.** Zotero [stops updating a citation](https://www.zotero.org/support/word_processor_plugin_usage) that you edit by hand.
- **Let one person at a time insert citations in a shared document.** Zotero warns that [citations can be damaged](https://www.zotero.org/support/google_docs) when coauthors edit them at the same time.
- **Check each imported entry against the source.** Imported entries can have missing or wrong fields, so follow the [Verify each bibliography entry](../chapters/citations-evidence.llms.md#verify-each-bibliography-entry) section.
- **Prepare the document before you move it to another word processor.** Zotero’s citations [lose their link to your library](https://www.zotero.org/support/kb/moving_documents_between_word_processors) unless you first use Zotero’s command for switching word processors.

Back to top

## References

Pimentel, João Felipe, Leonardo Murta, Vanessa Braganholo, and Juliana Freire. 2019. “A Large-Scale Study about Quality and Reproducibility of Jupyter Notebooks.” *2019 IEEE/ACM 16th International Conference on Mining Software Repositories (MSR)*, 507–17. <https://doi.org/10.1109/MSR.2019.00077>.
