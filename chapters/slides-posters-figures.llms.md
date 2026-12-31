# Talks and posters

Code

Published

Last modified: 2026-12-31 01:54:51 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

Talks and posters carry the same research as a paper, but the audience has less time for them than a reader has for a paper. This chapter gives practical rules for talks, for posters, and for the abstract that you submit when you ask a conference to accept either. The [Figures and tables](../chapters/figures-and-tables.llms.md) chapter gives the rules for the figures in them.

# 1 Write a conference abstract that stands alone

To give a talk or a poster at a conference, you usually submit an abstract first. The reviewers see only the abstract, and a common reason for rejection is failing to follow the conference’s instructions ([Miller 2023](#ref-miller2023abstract)). For much research, nothing longer than the abstract ever appears: a review of studies that followed biomedical abstracts estimated that only 46.4% of the abstracts were published in full within 10 years ([Scherer et al. 2018](#ref-scherer2018abstracts)). So write an abstract that a reader can judge without the talk, the poster, or a paper.

If the conference asks for a full paper instead, follow the [structure of a paper](../chapters/paper-organization.llms.md#standard-paper-structure).

Before you write, read the conference’s instructions, and look for these facts:

- the limit on length, and whether it counts words or characters;
- the headings;
- the criteria that the reviewers will use;
- whether the conference accepts work without results;
- whether it accepts work that you have already presented or published;
- the last day on which you can edit the abstract, in case the results change before then.

As you write, follow the rules for a [structured abstract](../chapters/manuscript-submission.llms.md#structured-abstract), with the conference’s headings and limit in place of the journal’s. A conference abstract needs these rules too:

- **Give the results that you have:** state the main finding, and if it has a main number, give that number with its interval. Do not write “results will be discussed”, because a reviewer cannot judge a result that the abstract does not give.
- **Say when the results are not final:** give the dates or the number of [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation)s that they cover, the number that you plan to have, and what could still change.
- **Keep a running trial’s results confidential:** if a randomized trial has not reached its planned primary analysis, leave out its results unless its data monitoring committee has agreed to release them. Early results are unreliable, and knowing them can change who joins the trial and how they are treated ([Fleming et al. 2008](#ref-fleming2008interim)). Describe the design and the number of people enrolled instead.
- **Say so when you have no results:** if the conference accepts such work, give the question, the design, and the analysis that you plan, and do not write as if you had the finding. You may state your hypothesis. If the conference requires results, submit a part of the work that is finished, or wait for a later conference.
- **Match the title to the results:** state the finding in the title when the results are final. Otherwise, name the question and the design. If the abstract gives early results, say in the title that they are early.
- **Cut the background first:** when the abstract is too long, shorten the background, and then the details of the methods that do not affect how a reader interprets the result. Keep the number of observations, the interval, and any limitation that could change the main finding.

For a randomized trial, also use the checklist called CONSORT for Abstracts ([Hopewell et al. 2008](#ref-hopewell2008abstracts)). It covers conference abstracts as well as journal abstracts, and it asks for the status of the trial and for an author’s contact details.

Advice about the title differs. Miller ([2023](#ref-miller2023abstract)) says that the title should not include results. This guide states a final finding there, as it does in the [title of a paper](../chapters/paper-organization.llms.md#one-contribution), because a reader who scans the conference program then learns the finding. If the conference’s instructions rule out results in the title, follow the instructions.

Before you submit, get the approval of every author.

After the conference accepts the abstract, compare it with each later version of the work:

- If the main number has changed, or another number that affects the finding, give the old number, the new number, and the reason for the change.
- When you submit the paper, cite the abstract, and [tell the editor about it](../chapters/manuscript-submission.llms.md#cover-letter).

Such changes are common. Toma et al. ([2006](#ref-toma2006transition)) followed 186 randomized trials that were presented at meetings of the American College of Cardiology from 1999 to 2002. Of the 148 trials that were later published, 60 (41%) gave a different estimate for the primary outcome in the article than in the abstract.

> **NOTE:**
>
> **Example 1 (Two abstracts for a study that has not finished)**  
>
> Suppose that a team measures ozone in New York from May 1 to September 30, 1973, as in R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)). The abstract is due at the beginning of August. The conference is in the next year, and it accepts early results.
>
> > ❌ **Hot weather raises ozone in New York**
> >
> > Ozone is a serious problem in many cities around the world, and it has received much attention in recent years. We measured ozone and temperature in New York. Preliminary analyses are promising. Results will be presented, and their implications will be discussed.
>
> > ✅ **Comparison of ozone on warm and cooler days in New York, May to July 1973: early results**
> >
> > *Question:* Is ozone higher on days that reach 80 °F than on cooler days, and by how much?
> >
> > *Methods:* We compare ozone from 1 to 3 p.m. at Roosevelt Island on the two kinds of days. The temperature is the day’s maximum at LaGuardia Airport. The study will cover 153 days, May 1 to September 30.
> >
> > *Results:* These results cover the first 92 days, May 1 to July 31. Ozone was measured on 61 of them, and 21 of the 31 days without a measurement were in June. Ozone averaged 59.2 parts per billion on the 29 warm days and 21.8 on the 32 cooler days. We estimated a difference of 37.4 parts per billion (95% CI, 24.4 to 50.4).
> >
> > *Conclusions:* On the days measured so far, ozone averaged higher on warm days. The estimate may change when we add August and September. We did not test why the two kinds of days differ, so we cannot say that the heat raised the ozone.
>
> The ❌ abstract gives no number, and its title claims a cause that the study cannot show. Nearly half of its text is background. The ✅ abstract gives the main number with its interval, says how much of the study the number covers, and names the question and the design in its title instead of a finding that could change.
>
> By the time of the conference, all 153 days of the study have passed. The poster gives the final estimate, and beside it a note about the abstract:
>
> > Our abstract estimated that ozone averaged 37.4 parts per billion higher on warm days than on cooler days (95% CI, 24.4 to 50.4), from the 61 days measured through July 31. We now have 116 measured days, through September 30, and the estimate is 39.8 (95% CI, 30.0 to 49.7).

# 2 Guidelines for slide decks

When preparing slides for a lab meeting, conference, qualifying exam, or thesis defense, follow these guidelines:

- **Open with the problem**: State the problem that you work on in one or two sentences that every listener can follow, before you describe the data or the method. Assume that the audience knows less than you expect: Leek reports frequent complaints from listeners who got lost, and few about talks that were too basic ([Leek 2016](#ref-leek2016talks), Structure of your talk).
- **Always include slide numbers**: Slide numbers make feedback specific. During questions or a practice run, listeners need to refer back to a slide quickly (e.g., “On slide 14, how was that variable defined?”) instead of describing it or guessing where a topic occurred.
- **Complete, record, and review practice runs**: Before any significant presentation, rehearse the complete talk out loud, record the practice run (with screen recording software, a webcam, or your phone), and watch the recording. The recording shows your pacing, timing, filler words, and transitions, and whether slide text and figures stay legible on screen.
- **One main point per slide**: Limit the cognitive load of each slide. If a slide presents several findings or a complex argument, split it across consecutive slides so the audience can follow each point.
- **Prefer visual evidence**: Audiences cannot read dense paragraphs while listening to a speaker. Use clean charts, diagrams, and annotated figures instead of text-heavy bullet lists.
- **Direct attention**: Use callouts, annotations, or a sequential reveal so the audience looks at the part of the figure you are discussing.
- **Explain each figure aloud in three steps** ([Leek 2016](#ref-leek2016talks), What you should say out loud about figures in your talk): Say what the figure is meant to show, as in “this figure shows that our method is more accurate”. Then say what each axis shows. Then say what pattern to look for. You have seen the figure many times, and the audience has not.
- **Explain the data before each equation** ([Leek 2016](#ref-leek2016talks), About equations in your talks): After the data, say what the equation is for, what each symbol means, and how the equation relates them. Wherever you can, write words instead of symbols on the slide, as in “Expression = Noise + Signal”.
- **Show software working**: When you present a package or a pipeline, show live output, reproducible code, or a screenshot instead of only listing its features.
- **Ensure high contrast and readability**: Use large fonts and high-contrast colors. Check that axis labels, legends, and annotations can be read from the back of a large room or on a low-resolution projector.
- **Finish on time**: If you speak last and the speakers before you ran over, shorten your talk ([Leek 2016](#ref-leek2016talks), Finishing on time).
- **Post the slides online**: Listeners will not write down the links in your slides ([Leek 2016](#ref-leek2016talks), Where you should put your talk), so put the slides at one short address that listeners can remember, and show that address on the last slide.

# 3 Guidelines for posters

A visitor decides from a few steps away whether to stop at a poster, and often reads it while you stand beside it. Write it for that visitor:

- **Decide what you want from the visitor**: You may want a discussion, a collaborator, or someone to try your method. Choose the content and the style for that purpose ([Erren and Bourne 2007](#ref-erren2007posters), Rule 1).
- **State the main finding in large type**: Write one plain sentence that a visitor from another field can follow, and make it the largest text on the poster after the title.
- **Keep the methods and the limitations on the poster**: Put them in smaller type beside the main finding.
- **Cut the text**: Do not paste in the paper. Replace a paragraph with a graph wherever the graph shows the same finding ([Erren and Bourne 2007](#ref-erren2007posters), Rule 8).
- **Show the reading order**: Leave white space between the parts, and number the parts or join them with arrows ([Erren and Bourne 2007](#ref-erren2007posters), Rule 7).
- **Make the text large enough**: Use no type smaller than 24 points, and put the main points at eye level ([Erren and Bourne 2007](#ref-erren2007posters), Rule 7).
- **Make yourself reachable**: Print your email address and one short link to the paper or the poster file ([Erren and Bourne 2007](#ref-erren2007posters), Rule 10).

> **NOTE:**
>
> **Example 2 (Stating a poster’s main finding)**  
>
> A poster reports how ozone rises with temperature, from R’s [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) ([Chambers et al. 1983](#ref-chambers1983graphical)).
>
> > ❌ Ozone and temperature in New York, May to September 1973: a regression analysis
> >
> > ✅ Ozone in New York averaged 62 parts per billion on days that reached 80 degrees Fahrenheit, and 23 parts per billion on cooler days.
>
> The ❌ version names the topic, so a visitor must read the poster to learn what it found. The ✅ version states the finding in one plain sentence. Beside that sentence, the poster also gives the uncertainty of each average, and says that 37 of the 153 days have no ozone reading.

People disagree about how much of a poster the main finding should fill. [Mike Morrison](https://www.everythinghertz.com/guests/mike-morrison)’s billboard design, often called \#betterposter, puts one plain sentence across the middle. The geoscientist [Martin Trauth](https://www.uni-potsdam.de/en/geo/institute/members/trauth-martin-h) [objects](https://www.insidehighered.com/news/2019/06/24/theres-movement-better-scientific-posters-are-they-really-better) that the sentence wastes space that the content needs. Two studies compared the design with traditional posters:

- Lewis et al. ([2025](#ref-lewis2025poster)) compared 94 people at a medical conference. Each was randomly assigned to read a traditional poster or a billboard poster with the same content. On a 10-question test, the billboard group averaged 7.3 and the traditional group 6.8, a difference that was not statistically significant. On the two questions about the main message, the billboard group averaged 1.8 out of 2 and the traditional group 1.5. The authors call that second comparison exploratory.
- Oronje et al. ([2024](#ref-oronje2024billboard)) asked for opinions at two conferences, one of which had posters of both kinds. Of the 33 visitors who answered there, 82% preferred the billboard design for understanding the main message, and 67% preferred the traditional design for understanding the details and the rigor of the study. Morrison is an author of this preprint.

Neither study settles the question, so this guide keeps both parts: a large main finding, with the methods and the limitations beside it.

# 4 Presentation and poster resources

- [The Leek group guide to giving talks](https://github.com/jtleek/talkguide) - advice for students in statistics and computational biology on planning each kind of talk, from a group meeting to a job talk, and on answering hard questions. The guide argues that a talk should interest people in the work more than teach it, because no talk can fully explain a complicated idea in an hour.
- How to tell a compelling story in scientific presentations ([Kirchoff 2021](#ref-kirchoff2021))
- The science of storytelling: the David Attenborough style of scientific presentation ([Ratcliff 2023](#ref-ratcliff2023))
- [How to create a better research poster in less time](https://www.youtube.com/watch?v=1RwJbhkCA58) - Mike Morrison’s video introducing the \#betterposter template
- [Towards an “#evenbetterposter”](https://mitcommlab.mit.edu/be/2023/09/27/toward-an-evenbetterposter-improving-the-betterposter-template/) - the MIT Biological Engineering Communication Lab’s improvements to that template

> **NOTE:**
>
> Several of the resource links in the slide deck section began in the [Benjamin-Chung Lab Manual](https://jadebc.github.io/lab-manual/) by Jade Benjamin-Chung.

For further reading, see the [Professional Development](https://ucd-serg.github.io/lab-manual/professional-development.html) and [Resources](https://ucd-serg.github.io/lab-manual/resources.html) chapters of the UCD-SERG lab manual.

Back to top

## References

Chambers, John M., William S. Cleveland, Beat Kleiner, and Paul A. Tukey. 1983. *Graphical Methods for Data Analysis*. Wadsworth & Brooks/Cole.

Erren, Thomas C., and Philip E. Bourne. 2007. “Ten Simple Rules for a Good Poster Presentation.” *PLoS Computational Biology* 3 (5): e102. <https://doi.org/10.1371/journal.pcbi.0030102>.

Fleming, Thomas R., Katrina Sharples, John McCall, Andrew Moore, Anthony Rodgers, and Ralph Stewart. 2008. “Maintaining Confidentiality of Interim Data to Enhance Trial Integrity and Credibility.” *Clinical Trials* 5 (2): 157–67. <https://doi.org/10.1177/1740774508089459>.

Hopewell, Sally, Mike Clarke, David Moher, et al. 2008. “CONSORT for Reporting Randomized Controlled Trials in Journal and Conference Abstracts: Explanation and Elaboration.” *PLoS Medicine* 5 (1): e20. <https://doi.org/10.1371/journal.pmed.0050020>.

Kirchoff, Bruce. 2021. “How to Tell a Compelling Story in Scientific Presentations.” *Nature* 600 (7890): S88–89. <https://doi.org/10.1038/d41586-021-03603-2>.

Leek, Jeff. 2016. *The Leek Group Guide to Giving Talks*. GitHub repository. <https://github.com/jtleek/talkguide>.

Lewis, Meghan N., Nolan Feola, Kayla Watson, Wade Kvatum, and Sabrina L. Silver. 2025. “BetterPoster: Knowledge Transfer by Poster Design: A Randomized Controlled Trial.” *PRiMER* 9: 52. <https://doi.org/10.22454/PRiMER.2025.182427>.

Miller, Andrew G. 2023. “How to Write an Abstract for Presentation at a Scientific Meeting.” *Respiratory Care* 68 (11): 1569–75. <https://doi.org/10.4187/respcare.11101>.

Oronje, Benard, Mike Morrison, Chris Suharlim, Kimberly Folkman, Angela Glaude-Hosh, and Victoria Jeisy-Scott. 2024. *Billboard-Style Posters Preferred Overall at Two Conferences, but Should Include More Methods and Limitations*. Qeios preprint. <https://doi.org/10.32388/P7N5BO.2>.

Ratcliff, William C. 2023. “The Science of Storytelling: The David Attenborough Style of Scientific Presentation.” *Trends in Molecular Medicine* 29 (9): 675–77. <https://doi.org/10.1016/j.molmed.2023.05.002>.

Scherer, Roberta W., Joerg J. Meerpohl, Nadine Pfeifer, Christine Schmucker, Guido Schwarzer, and Erik von Elm. 2018. “Full Publication of Results Initially Presented in Abstracts.” *Cochrane Database of Systematic Reviews*, no. 11: MR000005. <https://doi.org/10.1002/14651858.MR000005.pub4>.

Toma, Mustafa, Finlay A. McAlister, Liza Bialy, Denise Adams, Ben Vandermeer, and Paul W. Armstrong. 2006. “Transition from Meeting Abstract to Full-Length Journal Article for Randomized Controlled Trials.” *JAMA* 295 (11): 1281–87. <https://doi.org/10.1001/jama.295.11.1281>.
