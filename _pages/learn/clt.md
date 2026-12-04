---
layout: page
title: Why the bell curve shows up
permalink: /learn/clt/
description: The central limit theorem with dice you can average. Notes by Nav, lesson 3 of 3 (pilot).
nav: false
---
{% include learn_widget_css.html %}

<p class="lesson-meta">Notes by Nav · probability · about 5 minutes · <a href="/learn/lln/">← law of large numbers</a></p>

**The question.** One die roll is flat: every face is equally likely. Average a few rolls and a bell curve
appears. Where does it come from, and how wide is it?

**By the end** you can describe the shape and the width of the distribution of an average, and compute the width.

### The idea
Roll a fair $k$-sided die $n$ times and average. The law of large numbers says the average settles near the
centre $\mu = \frac{k+1}{2}$. The **central limit theorem** says more: for large $n$, the average is
approximately normal with

$$\text{centre } \mu, \qquad \text{spread } \frac{\sigma}{\sqrt n}, \qquad \sigma = \sqrt{\frac{k^2-1}{12}}
\text{ (the spread of one roll).}$$

The shape of a single roll doesn't matter: averages of many independent pieces end up bell-shaped.

### Try it
Bars: 4000 simulated averages. Red curve: the normal curve with centre $\mu$ and spread $\sigma/\sqrt n$. Slide
$n$ from 1 upward.

<div class="lw" data-widget="clt"></div>

### Worked example
A six-sided die: $\mu = 3.5$, $\sigma = \sqrt{35/12} \approx 1.708$. The average of 30 rolls has spread
$1.708/\sqrt{30} \approx 0.312$, so about 95% of such averages land within $3.5 \pm 2(0.312)$, roughly 2.9 to 4.1.

<details class="check"><summary><b>Check yourself:</b> to make the spread of the average half as big, how many more
rolls do you need?</summary>
<b>Four times as many.</b> The spread is $\sigma/\sqrt n$, so halving it needs $\sqrt n$ to double, i.e. $n$ to
quadruple. Try $n = 5$ and then $n = 20$ above.</details>

<p class="lesson-meta">Next: <a href="/learn/distributions/">distributions and the chance of an interval →</a></p>
