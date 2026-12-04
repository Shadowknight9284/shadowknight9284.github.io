---
layout: page
title: What 95% confidence actually means
permalink: /learn/coverage/
description: Fifty confidence intervals from fifty samples; about 95% of them catch the true mean. Notes by Nav.
nav: false
---
{% include learn_widget_css.html %}

<p class="lesson-meta">Notes by Nav · statistics · about 5 minutes · <a href="/learn/distributions/">← distributions</a> · <a href="/learn/acf/">autocorrelation →</a></p>

**The question.** A study reports "a 95% confidence interval of 48.1 to 55.9". Does that mean there's a 95% chance
the true value is in there?

**By the end** you can build a confidence interval for a mean and say precisely what its confidence level promises.

### The idea
Take a sample of size $n$ from a population with unknown mean $\mu$ and (here, for simplicity) known standard
deviation $\sigma$. The interval

$$\bar x \pm z \frac{\sigma}{\sqrt n}, \qquad z = 1.96 \text{ for } 95\%,$$

is a **procedure**. Before you sample, it has a 95% chance of producing an interval that contains $\mu$. After you
sample, $\mu$ is a fixed number and your interval either contains it or doesn't: the 95% describes how often the
method works over many samples, not this one interval.

### Try it
Each line is the interval from one fresh sample; the green line is the true mean. Red intervals missed it. Change
the level and sample size, and draw new samples.

<div class="lw" data-widget="coverage"></div>

### Worked example
$n = 25$ measurements, $\sigma = 10$, sample mean $\bar x = 52$. The 95% interval is

$$52 \pm 1.96 \cdot \frac{10}{\sqrt{25}} = 52 \pm 3.92 = (48.08,\ 55.92).$$

A 99% interval uses $z \approx 2.576$: $52 \pm 5.15$, wider. More confidence costs width; more data buys it back.

<details class="check"><summary><b>Check yourself:</b> you want the 95% interval half as wide. How many measurements
do you need?</summary>
<b>Four times as many</b> ($n = 100$ here). The half-width is $1.96\,\sigma/\sqrt n$, so halving it needs
$\sqrt n$ to double. Set the sample size to 20 and then 80 above and compare.</details>
