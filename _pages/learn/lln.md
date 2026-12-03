---
layout: page
title: Why averages settle down
permalink: /learn/lln/
description: The law of large numbers with coin flips you can rerun. Notes by Nav, lesson 2 of 3 (pilot).
nav: false
---
{% include learn_widget_css.html %}

<p class="lesson-meta">Notes by Nav · probability · about 4 minutes · <a href="/learn/bayes/">← Bayes</a> ·
<a href="/learn/clt/">next: central limit theorem →</a></p>

**The question.** Flip a fair coin 10 times and you might see 7 heads. Flip it 1000 times and you'll almost never
see 700. Why does the share of heads get *more* predictable as you flip more?

**By the end** you can state the law of large numbers, see it happen, and say what it does and doesn't promise.

### The idea
Let $X_1, X_2, \dots$ be independent trials, each 1 (success) with probability $p$ and 0 otherwise. The running
average after $n$ trials is

$$\bar X_n = \frac{X_1 + \dots + X_n}{n}.$$

The **law of large numbers** says $\bar X_n \to p$ as $n$ grows. The reason: the average's spread is
$\sqrt{p(1-p)/n}$, which shrinks as $n$ grows, so big deviations from $p$ become rare.

What it does *not* say: that a run of tails makes heads "due". Early streaks don't get cancelled out; they get
diluted by everything that comes after.

### Try it
The blue line is the running share of successes; the dashed line is the true $p$. Press **new run** a few times.

<div class="lw" data-widget="lln"></div>

### Worked example
With $p = 0.5$: after 10 flips the spread is $\sqrt{0.25/10} \approx 0.16$, so 0.7 is unremarkable. After 1000
flips it is $\sqrt{0.25/1000} \approx 0.016$, so 0.7 would be more than 12 spreads away from 0.5: essentially
impossible.

<details class="check"><summary><b>Check yourself:</b> you've seen 8 tails in a row with a fair coin. Is the next flip
more likely to be heads?</summary>
<b>No.</b> Each flip is independent, so it's still 50%. The running average does return toward 0.5, but by being
outweighed by many future flips, not because the coin compensates. Try the widget: early wiggles never get
"paid back", they just shrink in importance.</details>

<p class="lesson-meta"><a href="/learn/clt/">Next: why the bell curve shows up →</a></p>
