# Reporting statistics

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 23:02:41 (PST)

> **NOTE:**
>
> Claude, an AI model made by Anthropic, drafted this chapter. The author reviews each change to the chapter before it is published.

This chapter gives the rules for reporting a statistical analysis in any document, such as a paper, a report, or a talk. They cover two subjects:

- how to write a number and its unit, how to describe the analysis behind it, and how to word the text around it;
- how to report [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value)s, ratios, [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s, [Bayesian](https://morrison-lab.github.io/sds/bayesian-inference.html#def-bayesian-paradigm) analyses, and [simulation studies](https://morrison-lab.github.io/sds/simulation-studies.html#def-simulation-study).

The number formats follow the *AMA Manual of Style*, which most clinical and health-services journals use. When you write for a journal, its instructions override the rules in this chapter. The [Preparing a manuscript for submission](../chapters/manuscript-submission.llms.md) chapter adds rules for [regression model](https://morrison-lab.github.io/rme/chapters/Intro-to-GLMs.html#def-regression-model)s, missing data, and causal aims.

# 1 Numbers in the text

## 1.1 Format each number

- Give each estimate with its 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval), in one consistent format, such as “0.82 (95% CI, 0.71 to 0.95)”. Use “to” rather than a dash when a bound is negative.

- Describe an estimate as an estimate, in the abstract too. Write “Under the stated difference-in-differences assumptions, we estimated that the intervention reduced time in notes by 1.26 minutes (95% CI, 0.68 to 1.84)”, not “Under the stated difference-in-differences assumptions, the intervention reduced time in notes by 1.26 minutes”. A point estimate stated as a bare fact seems to be a known value rather than an estimate from the data.

- Report exact *P* values to 2 or 3 decimal places (“*P* = .03”), and “*P* \< .001” below that, except in a [genome-wide association study](#powers-of-ten). AMA style uses a capital italic *P* and no leading zero. Never write “*P* = 0.000” or “NS”.

- Lead with estimates and intervals, not significance. Avoid “trend toward significance” and “marginally significant”. Use “significant” only in its statistical sense.

- When an interval is wide, say that the estimate **had more uncertainty**, rather than calling it “less precise” or “imprecise”. An interval that crosses the null is compatible with both benefit and harm, so say that too, rather than reporting “no effect”.

- Summarize roughly symmetric data with the mean (SD), skewed data with the median (IQR), and categorical data with counts and percentages.

- When you summarize data with a mean, describe how much the data vary with the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd), not with the standard error of the mean, and write “mean (SD)”, not “mean ± SD” ([Lang and Altman 2015](#ref-lang2015sampl)). The standard error of the mean is the estimated standard deviation of the [sample mean](../chapters/defining-terms.llms.md#def-sample-mean) over repeated samples. It says how precisely the sample estimates the mean, and it shrinks as the sample grows. A reader who sees “±” cannot tell which of the two follows it. For the lengths of tooth-growth cells (odontoblasts) in 60 guinea pigs, from R’s [`ToothGrowth` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/ToothGrowth.html):

  > ❌ The mean cell length was 18.8 ± 1.0.
  >
  > ✅ The mean (SD) cell length was 18.8 (7.6).

  The ❌ version gives the standard error without saying so, and makes the lengths seem far less varied than they are.

- Report no more decimal places than the data support. Give percentages to one decimal place, or whole numbers when n \< 100, and ratios to two decimal places. Use the same precision for the same quantity everywhere, and give a point estimate and both bounds of its interval the same number of decimal places: “1.26 (95% CI, 0.68 to 1.84)”, not “1.26 (95% CI, 0.675 to 1.84)”.

- Spell out a number that begins a sentence, or rewrite the sentence. Use digits for measurements and statistics.

- Put a space between a number and its unit (“5 mg”), and follow the other rules in the [Write each quantity with its unit](#quantities-with-units) section. When you write for a journal, follow its conventions for units and thousands separators.

- Report how you did the analysis as well as its numbers ([Lang and Altman 2015](#ref-lang2015sampl)):

  - which analyses you planned before you saw the data, and which are exploratory;
  - how you treated outliers;
  - whether each test was one-sided or two-sided, with the reason for a one-sided test;
  - when you can state it, the smallest effect that would matter in practice (in a clinical study, the smallest clinically important difference).

- Name the estimand and the estimator for every effect, for example “the average treatment effect on the treated, estimated with the Callaway and Sant’Anna difference-in-differences estimator”.

- Make the numbers in the abstract, text, tables, and figures agree. Generate every number that comes from the analysis with code, such as an inline R expression in Quarto, rather than typing it into the prose. A typed number goes stale when the data or the analysis changes, and nothing warns you that it no longer matches the tables.

## 1.2 Write each quantity with its unit

A measurement is a number times a unit, so the number alone does not say how large the quantity is. Most of these rules follow the two standard guides to the International System of Units (SI), from the international bureau that maintains it ([Bureau International des Poids et Mesures 2019, sec. 5](#ref-bipm2019si)) and from the US standards agency ([Thompson and Taylor 2008, chaps. 6, 7, 10](#ref-thompson2008si)):

- **Give a unit with every number that has one.** Such numbers include measurements and the [statistics](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) that you compute from them. A mean and a [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) have the unit of the values that they summarize. The [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of a regression line has the unit of the [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome) per unit of the [predictor](https://morrison-lab.github.io/pds/loss-risk.html#def-input), such as 3.9 feet of stopping distance for each mile per hour of speed.
- **Write the standard symbol or the full name, not an abbreviation that you make up.** Write “s” or “seconds”, not “sec”, and “cm³” or “cubic centimeters”, not “cc”. A symbol takes no plural “s”, and it takes a period only at the end of a sentence.
- **Keep the capital and small letters of a symbol.** A milligram is 1 mg, but 1 Mg is a megagram, which is 1,000 kg.
- **Do not mix symbols and names in one unit.** Write “m/s” or “meters per second”, not “meters/s”. One exception is a [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) per day, week, or other period of time: this book writes “5 mg/kg per day”, although both guides would use symbols throughout.
- **Use a symbol only after a number or in a label.** Write “we measured the time in hours”, not “we measured the time in h”. The NIST guide prefers symbols for measured values. Use the name instead when your readers may not know the symbol, or define the symbol where you first use it.
- **Put a space between the number and the symbol:** “5 mg”, “25 °C”. The marks for degrees, minutes, and seconds of an angle take no space, as in “30°”.
- **Divide only once in a unit.** “5 mg/kg/day” divides twice, and a reader has to guess the order. Write “5 mg/kg per day”, or put everything that you divide by in parentheses, as in “5 mg/(kg·day)”.
- **Show which numbers a unit belongs to.** Repeat the unit in a product: “51 mm × 25 mm”, not “51 × 25 mm”. Numbers in one list or range can share the unit after the last one, as in “0.5 and 1 mg” or “5 to 10 mg”, although the NIST guide would repeat the unit or add parentheses, as in “(5 to 10) mg”. A [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) in parentheses takes the unit of the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) before it, as in “1.26 minutes (95% CI, 0.68 to 1.84)”. In “25.5 (5.3) °C”, the mean and the standard deviation share one unit.
- **Describe the quantity in words, not inside the unit.** Write “the lead content was 5 ng/L”, not “the content was 5 ng Pb/L”.

In a table heading or an axis title, this book puts the unit in parentheses, as in “Temperature (°C)”. Some physical sciences divide by the unit instead, as in “*t*/°C”, which is the form that both guides show.

This book departs from both guides on three more details:

- no space before a percent sign, as in “12.6%”;
- a comma between thousands, as in “21,198”;
- no zero before the decimal point of a *P* value, as in “*P* = .03”.

Every other number between −1 and 1 keeps its zero, as in “0.25 s”.

> **NOTE:**
>
> **Example 1 (Reporting how fast plants take up carbon dioxide)**  
>
> The [`CO2` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/zCO2.html) in R hold 84 measurements of how fast grass plants took up carbon dioxide. The help page gives the unit as “umol/m^2 sec”.
>
> > ❌ The mean uptake was 33.5 umol/m^2 sec for plants from Quebec and 20.9 umol/m^2 sec for plants from Mississippi.
> >
> > ✅ The mean uptake was 33.5 µmol/(m²·s) for plants from Quebec and 20.9 µmol/(m²·s) for plants from Mississippi.
>
> The ❌ version copies the unit from the help page. It does not show whether the seconds divide or multiply, and it uses “u” and “sec” in place of the standard symbols. In the ✅ version, the parentheses show that the uptake is an amount per square meter and per second.

## 1.3 Choose a readable unit before a power of ten

> **NOTE:**
>
> **Definition 1 (Scientific notation)** A nonzero number is in **scientific notation** when it is written as the product of two numbers:
>
> - a number whose [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is at least 1 and less than 10;
> - a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-integer) of 10 whose [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) ([Wikipedia contributors 2026a](#ref-wikipedia_scientific_notation); [Wiktionary contributors 2026a](#ref-wiktionary_scientific_notation)).

> **NOTE:**
>
> **Example 2 (Two numbers in scientific notation)**  
>
> In [scientific notation](#def-scientific-notation), 0.000032 is $3.2 \times 10^{-5}$, and 45,600 is $4.56 \times 10^4$. The product $32 \times 10^{-6}$ also equals 0.000032, but it is not in scientific notation, because 32 is not less than 10.

> **NOTE:**
>
> **Definition 2 (Significant digit)** A digit of a written number is a **significant digit** when it reports something that the writer knows about the value, and does not only show the place of the other digits ([Wikipedia contributors 2026b](#ref-wikipedia_significant_figures); [Wiktionary contributors 2026b](#ref-wiktionary_significant_digit); [Thompson and Taylor 2008, sec. 7.9](#ref-thompson2008si)).

> **NOTE:**
>
> **Example 3 (Counting significant digits)**  
>
> A reader finds three [significant digits](#def-significant-digit) in 0.0320: 3, 2, and the last 0. The writer could have left out the last 0. Keeping it says that the value is nearer to 0.0320 than to 0.0319 or 0.0321. The zeros before the 3 only show the place of the 3.

A reader who meets a long string of zeros has to count them. If your field expects a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-integer) of ten, write one. Otherwise, take the first of these steps that works:

1.  **Change the unit to another one that your readers know.** Write “9.52 mg”, not “0.00952 g”. Aim for a number between 0.1 and 1,000, as the NIST guide suggests ([Thompson and Taylor 2008, sec. 7.9](#ref-thompson2008si)). When you compare several values, give them all in one unit, even if some of them fall outside that range.
2.  **Count in thousands or millions, or per thousand or per million.** A [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) per 100,000 people needs no long string of zeros. Write “21.2 million people” or “3.2 deaths per 100,000 people”. In many countries, “billion” is a million million ([Thompson and Taylor 2008, sec. 7.10.3](#ref-thompson2008si)). So for an international audience, write a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-integer) of ten instead of “billion” or a larger number word.
3.  **Write a power of ten.** Use [scientific notation](#def-scientific-notation) when neither step works. An electron has a mass of $9.11 \times 10^{-31}$ kg ([Wikipedia contributors 2026a](#ref-wikipedia_scientific_notation)), and no everyday unit is small enough for it.

When you write a power of ten:

- **Write it as mathematics, not as software prints it.** Write “$3.2 \times 10^{-5}$”, not “3.2e-05”. Keep the “e” form for code.
- **Use the same power for numbers that the reader compares,** such as an [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) and the ends of its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). The [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a fair coin lands heads 20 and 24 times in a row are $9.5 \times 10^{-7}$ and $0.6 \times 10^{-7}$. The reader sees at once that the first is about 16 times the second, which “$9.5 \times 10^{-7}$ and $6.0 \times 10^{-8}$” hides. The second number is then not in scientific notation, but the comparison matters more.
- **Keep it out of table headings and axis titles.** Under the heading “Population (×10³)”, a reader cannot tell whether you have already multiplied the numbers by 1,000 or whether the reader should. Write “Population (thousands)”. Tick labels follow the rules for [scientific figures](../chapters/figures-and-tables.llms.md#sec-scientific-figures).
- **Use it to show which zeros are [significant digits](#def-significant-digit).** “1,200 m” does not say whether you measured to the nearest meter or to the nearest 100 meters ([Thompson and Taylor 2008, sec. 7.9](#ref-thompson2008si)). “$1.20 \times 10^3$ m” and “1.20 km” both say that you measured to the nearest 10 meters. You can also say so in words: “1,200 m, to the nearest 10 m”.

A *P* value below .001 is still “*P* \< .001”, as the [Format each number](#format-each-number) section says. An exception is a genome-wide association study, which tests so many genetic variants that its threshold is far below .001. Give its small *P* values as powers of ten ([Cole 2015](#ref-cole2015digits), Table 1).

> **NOTE:**
>
> **Example 4 (Reporting a slope that is a very small number)**  
>
> R’s [`state.x77` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/state.html) give the life expectancy and the income per person of each US state around 1970. An author fits a [linear regression](https://morrison-lab.github.io/sds/correlation-regression.html#def-linear-regression) of life expectancy on income.
>
> > ❌ We [estimated](https://morrison-lab.github.io/sds/estimation.html#def-estimate) that life expectancy was 7.433e-04 years longer for each additional dollar of income per person (95% CI, 1.472e-04 to 1.340e-03).
> >
> > ✅ We estimated that life expectancy was 0.74 years longer for each additional \$1,000 of income per person (95% CI, 0.15 to 1.34).
>
> The ❌ version copies the software’s output. Its [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) mixes two [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-integer) of ten, so the upper end looks smaller than the [estimate](https://morrison-lab.github.io/sds/estimation.html#def-estimate) at first sight. The ✅ version counts income in thousands of dollars, and then needs no power of ten.

## 1.4 Convert a value to another unit

Use the units that your readers use. Add the value in a second unit, in parentheses, only if some readers need it. When you convert:

- **Convert first, and round last.** If you have the [data set](https://morrison-lab.github.io/sds/model-validation.html#def-data-set), convert its values and compute each [statistic](https://morrison-lab.github.io/sds/sufficiency.html#def-statistic) again.

- **Do not let the conversion add digits that you did not measure.** “About 5 miles (8.04672 km)” claims to know the distance to the nearest centimeter. Keep the fewest digits whose largest possible rounding error is no larger than that of the original value.

  - A route of 5 miles, rounded to the nearest mile, can be off by 0.5 miles, or 0.8 km. “8 km” can be off by only 0.5 km, so write “5 miles (8 km)”.
  - A length of 36 feet, rounded to the nearest foot, can be off by 0.5 feet, or 0.15 m. “11 m” can be off by 0.5 m, which is too much, so write “36 feet (11.0 m)”. The NIST guide reaches the same answer for this length ([Thompson and Taylor 2008, sec. B.7.2](#ref-thompson2008si)).

- **Convert a difference with the factor alone.** To change a temperature from °C to °F, you multiply by 1.8 and add 32. When you subtract one temperature from another, the two 32s cancel. So a rise of 1.5 °C is a rise of 2.7 °F, not 34.7 °F. The same holds for a [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) and for the width of a [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). A [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) takes the square of the factor.

- **Convert a [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) with two factors.** Multiply by the factor for the [outcome](https://morrison-lab.github.io/pds/loss-risk.html#def-outcome), and divide by the factor for the [predictor](https://morrison-lab.github.io/pds/loss-risk.html#def-input). A foot is 0.3048 m, and a mile is 1.609344 km, so a slope of 3.9 feet for each mile per hour is $3.9 \times 0.3048 / 1.609344 \approx 0.74$ meters for each kilometer per hour.

> **NOTE:**
>
> **Example 5 (Converting a mean and a standard deviation)**  
>
> The [`airquality` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/airquality.html) in R give the highest temperature of each day at LaGuardia Airport from May to September 1973. In degrees Fahrenheit, the mean is 77.9 and the [standard deviation](https://morrison-lab.github.io/pds/variance-covariance.html#def-sd) is 9.5.
>
> > ❌ The mean (SD) daily high was 25.5 (−12.5) °C.
> >
> > ✅ The mean (SD) daily high was 25.5 (5.3) °C.
>
> The ❌ version subtracts 32 from the standard deviation before it divides by 1.8. A standard deviation cannot be negative, so the reader can see this mistake. The same mistake in a difference can go unnoticed.

## 1.5 Say what each percentage is a percentage of

A [percentage](https://morrison-lab.github.io/mds/algebra-basics.html#def-percent) comes from dividing one number by another. The second number is the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator), and it is often the size of a group. The same count gives different percentages for groups of different sizes. So when a percentage describes part of a group, name the group in the sentence that gives the percentage. If you counted the group’s members yourself, also give the count behind the percentage and the size of the group. The SAMPL guidelines for medical papers ask for both numbers ([Lang and Altman 2015](#ref-lang2015sampl)).

When several percentages in a row describe parts of the same group, name the group once, before the first of them. Name the new group as soon as the group changes. In a table, name the group in the caption or in a heading.

Choose the denominator that answers your question:

- **How common is an outcome in each group?** Divide by the size of each group.
- **Who are the people with the outcome?** Divide by the number of people with the outcome.
- **How large is a change or a difference?** Divide the change or the difference by the value that you compare with, and say what that value is, such as last year’s enrollment or the rate in the placebo group. If a course grew from 50 students in 2025 to 60 in 2026, its enrollment rose by 20% from 2025, although the 10 added students are only 17% of the 2026 class. If the two values are themselves percentages, [say whether the change is in percentage points or in percent](#percentage-points).

When some values are missing, say whether the denominator includes them. Suppose that a clinic asks 50 patients a question. Of these patients, 40 answer, and 10 of those who answer say yes. Those 10 patients are 25% of the patients who answered and 20% of the patients who were asked.

> **NOTE:**
>
> **Example 6 (Reporting who survived a shipwreck)**  
>
> The [`Titanic` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Titanic.html) in R count the people on board by sex and by whether they survived. An author wants to say whether women and girls survived more often than men and boys.
>
> > ❌ Survival differed little by sex: 48.4% for women and girls, and 51.6% for men and boys.
> >
> > ✅ Of the 470 women and girls on board, 344 (73.2%) survived. Of the 1,731 men and boys, 367 (21.2%) survived.
>
> The ❌ version divides both counts by the 711 survivors, and does not say so. Its [percentage](https://morrison-lab.github.io/mds/algebra-basics.html#def-percent)s describe who the survivors were, so those percentages cannot show how often each group survived. The two percentages are close because two facts nearly cancel each other out: women and girls survived more than three times as often, but more than three times as many men and boys were on board. The ✅ version divides each count by the size of its own group, and shows that women and girls survived far more often.
>
> The percentages in the ❌ version would suit a different question, with their [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) named:
>
> > ✅ Of the 711 survivors, 344 (48.4%) were women or girls.

## 1.6 Give the number beside a word such as “likely”

Readers turn the same word into very different numbers. In a survey of 881 Dutch speakers, 90% of the readings of the Dutch word for “probable” fell between 41% and 86%, and statisticians varied about as much as everyone else ([Willems et al. 2020](#ref-willems2020variability)).

- State the number, and keep the word only beside the number. A study in 24 countries tested the probability words of the Intergovernmental Panel on Climate Change (IPCC). Readers took them to mean probabilities closer to 50% than the authors intended, and printing a range of numbers beside each word narrowed the gap ([Budescu et al. 2014](#ref-budescu2014interpretation)).
- Say what the number counts. A forecast of “a 30% chance of rain tomorrow” means rain on 30% of the days with such a forecast. People in four European cities preferred to read it as rain for 30% of the time ([Gigerenzer et al. 2005](#ref-gigerenzer2005rain)).
- If you are unsure of the number, give a range. Across a set of experiments, a range lowered readers’ trust in a number less than words such as “it could be somewhat higher or lower” did ([van der Bles et al. 2020](#ref-vanderbles2020effects)).
- If a report needs the same words many times, give each word one fixed range, and print the range each time you use the word. In the IPCC’s scale, “likely” means 66% to 100% ([Mastrandrea et al. 2010](#ref-mastrandrea2010guidance)), so write “likely (66% to 100%)”.
- Do not write that a hypothesis is “unlikely” because its [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value) is small. A *P* value [is not the probability that the hypothesis is true](https://morrison-lab.github.io/sds/inference.html#rem-p-value-not-posterior).

> **NOTE:**
>
> **Example 7 (Replacing “unlikely” with a count)**  
>
> The [`Titanic` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Titanic.html) in R count who survived when the ship sank.
>
> > ❌ Third-class passengers were unlikely to survive.
> >
> > ✅ Of the 706 third-class passengers, 178 (25.2%) survived.
>
> In the survey of Dutch speakers, the average reading of the word for “unlikely” was 16%, so a reader of the ❌ version may guess too low.

## 1.7 Check the words around a computed number

A number that code writes changes with the data. The words that you type around the number do not change. Any typed word that depends on the number can become false in this way. Watch for two kinds in particular:

- words for a direction, such as “increase”, “reduction”, or “fell”;
- words for a comparison, such as “most”, “the largest”, or “more than half”.

The build gives no warning, because a false sentence renders as well as a true one. So protect each such word in one of two ways:

- **Stop the build if the word is false.** Use a check such as R’s [`stopifnot()`](https://rdrr.io/r/base/stopifnot.html) or Python’s `assert`, in a [hidden chunk](../chapters/teaching-code.llms.md#hide-a-chunk-that-checks-the-page). Choose this way for a word that the document argues from, such as a word in the title, the abstract, or the conclusions. If that word becomes false, the argument needs a new look, and a different word is not enough.
- **Let code choose the word.** Choose this way for a routine report that states the number and argues nothing from it. Give the code a word for every case, including no change.

If you paste the numbers by hand, reread the whole sentence each time you replace a number.

Some direction words need a number with the opposite sign: an estimate of $-3$ reads “a reduction of 3”. Reverse the sign of each end of the [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) too, and then swap the two ends. An estimate of $-3$ with an interval from $-5$ to $-1$ becomes a reduction of 3 with an interval from 1 to 5.

> **NOTE:**
>
> **Example 8 (Reporting the level of a lake each year)**  
>
> R’s [`LakeHuron` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/LakeHuron.html) give the level of Lake Huron, in feet, for each year from 1875 to 1972. Suppose that a yearly report has one sentence about the lake. Code writes the two years and the drop, which is the earlier level minus the later level. The author typed the word “fell”. The report for 1964 is correct:
>
> > Lake Huron fell by 0.93 feet from 1963 to 1964.
>
> The next year, the lake rose, and the same source file produces a sentence that makes no sense:
>
> > ❌ Lake Huron fell by $-0.84$ feet from 1964 to 1965.
>
> This report argues nothing from the word, so code can choose between “rose” and “fell”, and print the size of the change without its sign:
>
> > ✅ Lake Huron rose by 0.84 feet from 1964 to 1965.
>
> For two years with equal levels, such as 1925 and 1926, code needs a sentence without a number, such as “The level of Lake Huron did not change from 1925 to 1926.”
>
> A report that goes on to explain the year’s drop needs a check that stops the build. The check is `stopifnot(drop > 0)`, where `drop` is the earlier level minus the later level. The check stops the build of the 1965 report, and the author rewrites the explanation. The check tests only the direction, so the author still rereads the explanation after every drop.

# 2 Results of an analysis

## 2.1 Do not sort results by significance

Report the estimate, its interval, and its [*P* value](https://morrison-lab.github.io/sds/inference.html#def-p-value) if you computed one, and do not divide your findings into significant ones and nonsignificant ones. A *P* value of .04 and a *P* value of .06 give nearly the same evidence, so they should not lead to opposite sentences. A *P* value above .05 does not show that the effect is zero.

> **NOTE:**
>
> **Example 9 (Reporting an estimate with a P value above .05)**  
>
> The [Physicians’ Health Study](https://phs.bwh.harvard.edu/phs1.htm) randomly assigned 22,071 male physicians in the United States to aspirin or placebo. Its report gives a [relative risk](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) of ulcer of 1.22, with a 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) from 0.98 to 1.53 and a *P* value of .08, from 169 cases of ulcer among 11,037 men given aspirin and 138 among 11,034 given placebo ([Steering Committee of the Physicians’ Health Study Research Group 1989](#ref-steering1989final)).
>
> > ❌ Aspirin did not increase the risk of ulcer (*P* = .08).
> >
> > ✅ We estimated that the risk of ulcer was 22% higher with aspirin than with placebo (169 of 11,037 men and 138 of 11,034, or 1.5% and 1.3%; relative risk, 1.22; 95% CI, 0.98 to 1.53; *P* = .08). The interval runs from a 2% lower risk to a 53% higher risk.
>
> The ❌ version reads a *P* value above .05 as proof of no effect, and hides an estimate that a patient would want to know.

Statisticians on both sides of a long debate report *P* values, but disagree about comparing them with a threshold and calling the result “significant”:

- **Stop using it**: the editors of a special issue of *The American Statistician* ask authors to drop “statistically significant” and its variants, such as asterisks in a table, and to report each *P* value as a number ([Wasserstein et al. 2019, 2](#ref-wasserstein2019moving)).
- **Keep the tests**: a task force of the American Statistical Association concludes that *P* values and significance tests make the conclusions of a study more rigorous when they are properly applied and interpreted. It adds that a threshold can help when someone must act on the finding, if the threshold is chosen from the goals of the study and the consequences of a wrong decision ([Benjamini et al. 2021](#ref-benjamini2021asa)).

Both ask for the uncertainty of each estimate, which this guide requires. This guide follows the editors in not sorting findings by a threshold, and leaves the word itself to you and your journal. If you do use “significant”, choose the threshold before you see the data, and report it. If you chose it afterward, say so.

## 2.2 Give absolute effects beside relative ones

For an outcome that either happens or does not, report how often it happened in each group as well as the ratio between the groups. The CONSORT guideline for randomized trials asks for both ([Hopewell et al. 2025](#ref-hopewell2025consort), item 26). A ratio hides how common the outcome is: a [relative risk](https://morrison-lab.github.io/sds/categorical-tests.html#def-risk-ratio) of 0.5 describes a fall from 2 in 10 to 1 in 10, and also a fall from 2 in 10,000 to 1 in 10,000.

> **NOTE:**
>
> **Example 10 (Reporting the rate of heart attack in each group)**  
>
> In the Physicians’ Health Study, the rate of heart attack was 254.8 per 100,000 men per year with aspirin and 439.7 with placebo ([Steering Committee of the Physicians’ Health Study Research Group 1989](#ref-steering1989final)).
>
> > ❌ We estimated that aspirin lowered the risk of heart attack by 44% (relative risk, 0.56; 95% CI, 0.45 to 0.70).
> >
> > ✅ We estimated that aspirin lowered the risk of heart attack by 44% (relative risk, 0.56; 95% CI, 0.45 to 0.70), from 439.7 to 254.8 heart attacks per 100,000 men per year.
>
> The ✅ version shows that the difference is about 185 heart attacks per 100,000 men per year, or fewer than 2 per 1,000 men per year.
>
> The two rates have a ratio of 0.58, not 0.56, so the published relative risk is not the plain ratio of these rates. When your own numbers differ this way, say why, such as an adjustment for age.

When a percentage changes, say whether the change is in percentage points or in percent. A rise from 4% to 6% is a rise of 2 percentage points, and it is also a rise of 50%.

## 2.3 Describe a confidence interval without misreading it

Do not write a sentence that claims more than a [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval) shows. Greenland et al. ([2016](#ref-greenland2016statistical)) number the common misreadings. Four of them, with their numbers, are:

- **“The true value has a 95% probability of lying in this interval”** (misreading 19). The 95% describes the method: over many valid studies, 95% of the intervals would contain the true value. For a probability statement about the [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) itself, report a [credible interval](https://morrison-lab.github.io/sds/bayesian-inference.html#def-credible-interval), which needs a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior).
- **“The data rule out every value outside the interval”** (misreading 20). The interval depends on the assumptions of the model and on the choice of 95%.
- **“The two intervals overlap, so the difference is not significant”** (misreading 21). Two intervals can overlap even though the interval for the difference excludes zero. Estimate the difference and report its own interval. An interval for the difference that includes zero does not show that the groups are the same either (see the [Do not sort results by significance](#significance) section).
- **“This interval excludes the null value and that one includes it, so this one is more precise”** (misreading 23). The width of an interval shows how much uncertainty the estimate has. Whether the interval includes the null value does not.

> **NOTE:**
>
> **Example 11 (Comparing two groups whose intervals overlap)**  
>
> The [`birthwt` data](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/birthwt.html) in the R package MASS record 189 births at one hospital. The mean birth weight was 3,056 g for the 115 mothers who did not smoke during pregnancy (95% CI, 2,917 to 3,195) and 2,772 g for the 74 mothers who did (95% CI, 2,619 to 2,925).
>
> > ❌ The [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s overlap, so birth weight did not differ by smoking.
> >
> > ✅ Mean birth weight was 284 g lower for the mothers who smoked than for the mothers who did not (95% CI, 79 to 489; Welch’s *t* interval).
>
> The two [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s share the values from 2,917 to 2,925 g, but the interval for the difference excludes zero. The difference compares the two groups as observed, so it does not by itself show that smoking caused the lower weight.

## 2.4 Report a Bayesian analysis in full

A [Bayesian](https://morrison-lab.github.io/sds/bayesian-inference.html#def-bayesian-paradigm) analysis needs choices that a [frequentist](https://morrison-lab.github.io/sds/bayesian-inference.html#def-frequentist-paradigm) analysis does not, such as a [prior](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior), so report them along with the usual details. The main items in the Bayesian Analysis Reporting Guidelines ([Kruschke 2021](#ref-kruschke2021bayesian)) are:

- **Model.** Give the outcome, the predictors, and the [likelihood](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik), and say what each [parameter](https://morrison-lab.github.io/lds/chapters/first-model.html#def-parameter) means.
- **Choice of prior.** Give a prior for every parameter, with the reason for it, and a [prior predictive check](https://morrison-lab.github.io/sds/bayesian-inference.html#def-prior-predictive-check).
- **Computation.** Name the software and its version. For [Markov chain Monte Carlo](https://morrison-lab.github.io/rme/chapters/mcmc.html#def-mcmc), give the evidence that the chains converged, meaning that they agree on where the parameter lies, and the effective sample size for each parameter, which is the number of independent draws that would be as precise.
- **Posterior.** Check that the [fitted model](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) can reproduce the data with a [posterior predictive check](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior-predictive-check). Then summarize the [posterior distribution](https://morrison-lab.github.io/sds/bayesian-inference.html#def-posterior) of each parameter of interest with a central value and a [credible interval](https://morrison-lab.github.io/sds/bayesian-inference.html#def-credible-interval). Say which central value and which kind of interval you used, such as a median with an equal-tailed interval, and what probability the interval holds.
- **Decisions.** If you decide whether an effect is present, give the rule, its threshold, and the reason for the threshold. If you compare models, give the posterior probability of each model or the Bayes factor, which says how many times as probable the data are under one model as under the other.
- **Sensitivity.** Show how the estimates, and any decisions, change under other reasonable priors.
- **Code and data.** Share both, with simulated data if you cannot share the real data.

Call the interval a credible interval, not a [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval). A credible interval gives a probability for the parameter, given the model and the prior, and a confidence interval describes how a method performs over repeated samples.

## 2.5 Report a simulation study in full

A [simulation study](https://morrison-lab.github.io/sds/simulation-studies.html#def-simulation-study) is an experiment that you run on a computer ([Morris et al. 2019](#ref-morris2019using), Abstract). The simplest one repeats one method on many datasets from one process. A larger one compares several methods on several processes. Report it as you would report any other experiment: say what you did, what you found, and how uncertain the numbers are.

Describe the design in five parts, in the order that Morris et al. ([2019, sec. 6.1](#ref-morris2019using)) propose:

- **Aims.** Say what question the simulation answers.
- **Data.** Give each [data-generating process](https://morrison-lab.github.io/sds/simulation-studies.html#def-data-generating-process), with its [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution)s, its [parameter](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population-parameter) values, and its sample sizes. Say why you chose those values.
- **[Estimands](https://morrison-lab.github.io/sds/estimation.html#def-estimand).** Name the estimand, which is the quantity that the methods estimate. If the methods do something else, such as test a hypothesis, name that target instead.
- **Methods.** Name every method that you compared, and say why you chose it.
- **Performance measures.** Define each measure of how well a method works, such as its [bias](https://morrison-lab.github.io/sds/estimation.html#def-bias) or its [coverage probability](https://morrison-lab.github.io/sds/inference.html#def-coverage-probability), and say which value would be ideal.

Then give the facts that show how far a reader can trust the numbers:

- **Number of [replications](https://morrison-lab.github.io/sds/simulation-studies.html#def-replication).** Give the number, and the reason for it. Choose a number that makes the [Monte Carlo standard error](https://morrison-lab.github.io/sds/simulation-studies.html#def-monte-carlo-standard-error) small beside the smallest difference that would matter to you. When the coverage is near 95%, its Monte Carlo standard error is about 0.7 percentage points with 1,000 replications and about 0.2 percentage points with 10,000.
- **Monte Carlo standard errors.** Give one for each performance estimate. If they would crowd a table, give the largest one in the caption ([Morris et al. 2019, sec. 6.2](#ref-morris2019using)).
- **Failures.** For each method and each data-generating process, say in how many replications the method gave no usable answer, and what you did with those replications. A method can fail on the datasets that are hardest for it ([Siepe et al. 2024](#ref-siepe2024simulation)). If you leave out those datasets, the method can look better than it is.
- **Code.** Share the code and the [seed](https://morrison-lab.github.io/sds/simulation-studies.html#def-seed), and name the software and its version.

Many published studies leave these facts out. Siepe et al. ([2024](#ref-siepe2024simulation)) reviewed 100 articles with at least one simulation study, from three psychology methods journals in 2021 and 2022. Of these articles:

- 8% gave a reason for the number of replications;
- 23% showed how uncertain their performance estimates were;
- 19% reported whether the methods gave usable answers;
- 36% had code that the reviewers could open.

Limit each conclusion to the data-generating processes that you simulated. Report the ones where the method that you recommend did worse, as well as the ones where it did better.

> **NOTE:**
>
> **Example 12 (Reporting a simulation of two confidence intervals)**  
>
> A study compares two 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s for the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a “yes” answer: the [Wald interval](https://morrison-lab.github.io/sds/intro-MLEs.html#def-wald-ci) and Wilson’s interval ([Wilson 1927](#ref-wilson1927probable)). This code runs the simulation and prints the estimated coverage of each interval, which [Table 1](#tbl-simulation-coverage) repeats as percentages:
>
> Show R code
>
> ``` downlit
> n_replications <- 10000
> n_answers <- 20
> probabilities <- c(0.1, 0.3, 0.5)
> true_probability <- rep(probabilities, each = n_replications)
> n_datasets <- length(true_probability)
>
> # the number of "yes" answers in each simulated dataset
> set.seed(2026)
> n_yes <- rbinom(
>   n_datasets,
>   size = n_answers,
>   prob = true_probability
> )
> estimate <- n_yes / n_answers
> variance <- estimate * (1 - estimate) / n_answers
> z <- qnorm(0.975)
>
> # each interval is a center, plus or minus a margin
> wald_margin <- z * sqrt(variance)
> wilson_scale <- 1 + z^2 / n_answers
> wilson_center <- (estimate + z^2 / (2 * n_answers)) / wilson_scale
> wilson_root <- sqrt(variance + z^2 / (4 * n_answers^2))
> wilson_margin <- z * wilson_root / wilson_scale
>
> # does the interval contain the true probability?
> wald_covers <- abs(estimate - true_probability) <= wald_margin
> wilson_covers <- abs(wilson_center - true_probability) <= wilson_margin
>
> # one column for each probability,
> # first for the Wald interval, then for Wilson's
> all_covers <- c(wald_covers, wilson_covers)
> covers <- matrix(all_covers, nrow = n_replications)
> coverage <- colMeans(covers)
> coverage
> #> [1] 0.8743 0.9436 0.9595 0.9572 0.9739 0.9595
> ```
>
> | Probability of a “yes” | Wald interval | Wilson’s interval |
> |-----------------------:|--------------:|------------------:|
> |                    10% |  87.4% (0.33) |      95.7% (0.20) |
> |                    30% |  94.4% (0.23) |      97.4% (0.16) |
> |                    50% |  96.0% (0.20) |      96.0% (0.20) |
>
> Table 1: Estimated coverage of two 95% [confidence interval](../chapters/defining-terms.llms.md#def-confidence-interval)s for a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Each estimate comes from 10,000 simulated datasets of 20 answers, and its Monte Carlo standard error, in percentage points, is in parentheses.
>
> > ❌ We simulated data and computed both intervals. Wilson’s interval had better coverage than the Wald interval (95.7% against 87.4%), so it should always be used.
> >
> > ✅
> >
> > - **Aim:** We asked how often each 95% interval contains the true probability when the sample is small.
> > - **Data:** Each simulated dataset held 20 [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) yes-or-no answers, so the number of “yes” answers had a [binomial distribution](https://morrison-lab.github.io/pds/distributions.html#def-binomial). We chose 20 because the two intervals are almost the same in a large sample. The probability of a “yes” was 10%, 30%, or 50%, to go from a rare answer to an even split.
> > - **[Estimand](https://morrison-lab.github.io/sds/estimation.html#def-estimand):** the probability of a “yes”.
> > - **Methods:** We chose the Wald interval because it is the simplest. We chose Wilson’s interval because it keeps a positive width even when no answer is a “yes”.
> > - **Performance measure:** the [coverage probability](https://morrison-lab.github.io/sds/inference.html#def-coverage-probability), which is the probability that the interval contains the true probability of a “yes”. The ideal value is 95%. We judged each interval by the distance of its coverage from 95%, above or below.
> > - **[Replications](https://morrison-lab.github.io/sds/simulation-studies.html#def-replication):** We simulated 10,000 datasets for each probability, and used the same datasets for both methods. A difference in coverage of less than 2 percentage points would not change our choice of interval. So we wanted every Monte Carlo standard error to be at most 0.5 percentage points, and 10,000 replications guarantee that for any coverage.
> > - **Failures:** Both methods gave an interval for every dataset. The Wald interval has a width of zero when no answer is a “yes”. There were 1,238 such datasets with a probability of 10%, 4 with a probability of 30%, and none with a probability of 50%. We kept these datasets, and counted each interval of zero width as one that misses the true probability.
> > - **Code:** The supplement has the code, for R 4.6.2, and the [seed](https://morrison-lab.github.io/sds/simulation-studies.html#def-seed).
> >
> > [Table 1](#tbl-simulation-coverage) gives the results. When the probability was 10%, the estimated coverage of the Wald interval was 7.6 percentage points below 95%, and the estimated coverage of Wilson’s interval was 0.7 percentage points above 95%. When the probability was 30%, the Wald interval was the closer of the two: its estimated coverage was 0.6 percentage points below 95%, and the estimated coverage of Wilson’s interval was 2.4 percentage points above 95%. When the probability was 50%, the two intervals had the same estimated coverage. We simulated one sample size and three probabilities, so these results do not show how the intervals compare for any others.
>
> The ❌ version gives only the setting where Wilson’s interval did best against the Wald interval. It does not say what that setting was, and it draws a conclusion about every setting. A reader of the ✅ version can repeat the simulation, and can see that neither interval was the closer one to 95% at every probability.

Back to top

## References

Benjamini, Yoav, Richard D. De Veaux, Bradley Efron, et al. 2021. “The ASA President’s Task Force Statement on Statistical Significance and Replicability.” *The Annals of Applied Statistics* 15 (3): 1084–85. <https://doi.org/10.1214/21-AOAS1501>.

Budescu, David V., Han-Hui Por, Stephen B. Broomell, and Michael Smithson. 2014. “The Interpretation of IPCC Probabilistic Statements Around the World.” *Nature Climate Change* 4 (6): 508–12. <https://doi.org/10.1038/nclimate2194>.

Bureau International des Poids et Mesures. 2019. *The International System of Units (SI)*. 9th ed. Bureau International des Poids et Mesures. <https://doi.org/10.59161/AUEZ1291>.

Cole, T. J. 2015. “Too Many Digits: The Presentation of Numerical Data.” *Archives of Disease in Childhood* 100 (7): 608–9. <https://doi.org/10.1136/archdischild-2014-307149>.

Gigerenzer, Gerd, Ralph Hertwig, Eva van den Broek, Barbara Fasolo, and Konstantinos V. Katsikopoulos. 2005. “‘A 30% Chance of Rain Tomorrow’: How Does the Public Understand Probabilistic Weather Forecasts?” *Risk Analysis* 25 (3): 623–29. <https://doi.org/10.1111/j.1539-6924.2005.00608.x>.

Greenland, Sander, Stephen J. Senn, Kenneth J. Rothman, et al. 2016. “Statistical Tests, P Values, Confidence Intervals, and Power: A Guide to Misinterpretations.” *European Journal of Epidemiology* 31 (4): 337–50. <https://doi.org/10.1007/s10654-016-0149-3>.

Hopewell, Sally, An-Wen Chan, Gary S. Collins, et al. 2025. “CONSORT 2025 Statement: Updated Guideline for Reporting Randomised Trials.” *PLOS Medicine* 22 (4): e1004587. <https://doi.org/10.1371/journal.pmed.1004587>.

Kruschke, John K. 2021. “Bayesian Analysis Reporting Guidelines.” *Nature Human Behaviour* 5 (10): 1282–91. <https://doi.org/10.1038/s41562-021-01177-7>.

Lang, Thomas A., and Douglas G. Altman. 2015. “Basic Statistical Reporting for Articles Published in Biomedical Journals: The ‘Statistical Analyses and Methods in the Published Literature’ or the SAMPL Guidelines.” *International Journal of Nursing Studies* 52 (1): 5–9. <https://www.equator-network.org/reporting-guidelines/sampl/>.

Mastrandrea, Michael D., Christopher B. Field, Thomas F. Stocker, et al. 2010. *Guidance Note for Lead Authors of the IPCC Fifth Assessment Report on Consistent Treatment of Uncertainties*. Intergovernmental Panel on Climate Change. <https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf>.

Morris, Tim P., Ian R. White, and Michael J. Crowther. 2019. “Using Simulation Studies to Evaluate Statistical Methods.” *Statistics in Medicine* 38 (11): 2074–102. <https://doi.org/10.1002/sim.8086>.

Siepe, Björn S., František Bartoš, Tim P. Morris, Anne-Laure Boulesteix, Daniel W. Heck, and Samuel Pawel. 2024. “Simulation Studies for Methodological Research in Psychology: A Standardized Template for Planning, Preregistration, and Reporting.” *Psychological Methods*, ahead of print. <https://doi.org/10.1037/met0000695>.

Steering Committee of the Physicians’ Health Study Research Group. 1989. “Final Report on the Aspirin Component of the Ongoing Physicians’ Health Study.” *New England Journal of Medicine* 321 (3): 129–35. <https://doi.org/10.1056/NEJM198907203210301>.

Thompson, Ambler, and Barry N. Taylor. 2008. *Guide for the Use of the International System of Units (SI)*. NIST Special Publication No. 811. National Institute of Standards; Technology. <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf>.

van der Bles, Anne Marthe, Sander van der Linden, Alexandra L. J. Freeman, and David J. Spiegelhalter. 2020. “The Effects of Communicating Uncertainty on Public Trust in Facts and Numbers.” *Proceedings of the National Academy of Sciences* 117 (14): 7672–83. <https://doi.org/10.1073/pnas.1913678117>.

Wasserstein, Ronald L., Allen L. Schirm, and Nicole A. Lazar. 2019. “Moving to a World Beyond ‘p \< 0.05’.” *The American Statistician* 73 (sup1): 1–19. <https://doi.org/10.1080/00031305.2019.1583913>.

Wikipedia contributors. 2026a. *Scientific Notation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Scientific_notation>.

Wikipedia contributors. 2026b. *Significant Figures — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Significant_figures>.

Wiktionary contributors. 2026a. *Scientific Notation — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/scientific_notation>.

Wiktionary contributors. 2026b. *Significant Digit — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/significant_digit>.

Willems, Sanne, Casper Albers, and Ionica Smeets. 2020. “Variability in the Interpretation of Probability Phrases Used in Dutch News Articles: A Risk for Miscommunication.” *JCOM: Journal of Science Communication* 19 (2): A03. <https://doi.org/10.22323/2.19020203>.

Wilson, Edwin B. 1927. “Probable Inference, the Law of Succession, and Statistical Inference.” *Journal of the American Statistical Association* 22 (158): 209–12. <https://doi.org/10.1080/01621459.1927.10502953>.
