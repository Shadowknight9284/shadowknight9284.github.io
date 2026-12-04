---
layout: page
title: What are the chances it lands there?
permalink: /learn/distributions/
description: Four common distributions, the chance of landing in an interval, and what the mean and standard deviation measure. Notes by Nav.
nav: false
---
{% include learn_widget_css.html %}

<p class="lesson-meta">Notes by Nav · probability · about 6 minutes · <a href="/learn/clt/">← central limit theorem</a> · <a href="/learn/coverage/">confidence intervals →</a></p>

**The question.** A distribution says how likely each value of a random quantity is. How do you read the chance
that it lands between two numbers, and what do the mean and standard deviation tell you about the shape?

**By the end** you can compute $P(a \le X \le b)$ for a normal, binomial, Poisson or exponential variable and say
what $\mu$ and $\sigma$ mean on the picture.

### The idea
- **Counts** (binomial, Poisson) put probability on whole numbers: $P(a \le X \le b)$ is the sum of the bars from
  $a$ to $b$.
- **Measurements** (normal, exponential) spread probability along a line: $P(a \le X \le b)$ is the **area** under
  the curve between $a$ and $b$, i.e. $F(b) - F(a)$ with $F$ the cumulative distribution function.
- The **mean** $\mu$ is the balance point; the **standard deviation** $\sigma$ is the typical distance from it.

| | values | mean | variance |
|---|---|---|---|
| $N(\mu, \sigma^2)$ | any real number | $\mu$ | $\sigma^2$ |
| $\mathrm{Bin}(n, p)$ | $0, 1, \dots, n$ | $np$ | $np(1-p)$ |
| $\mathrm{Poisson}(\lambda)$ | $0, 1, 2, \dots$ | $\lambda$ | $\lambda$ |
| $\mathrm{Exp}(r)$ | $x \ge 0$ | $1/r$ | $1/r^2$ |

### Try it
Pick a distribution, change its parameters, and move $a$ and $b$. Red is the part counted in the probability; the
green dashed line is the mean.

<div class="lw" data-widget="distribution"></div>

### Worked example
Ten fair coin flips, $X$ = number of heads, so $X \sim \mathrm{Bin}(10, 0.5)$ with $\mu = 5$ and
$\sigma = \sqrt{2.5} \approx 1.58$. The chance of landing within one standard deviation of the mean is the chance
of 4, 5 or 6 heads:

$$P(4 \le X \le 6) = \frac{\binom{10}{4} + \binom{10}{5} + \binom{10}{6}}{2^{10}} = \frac{210 + 252 + 210}{1024}
= \frac{672}{1024} \approx 0.656.$$

For a normal variable the same "within one $\sigma$" chance is $\Phi(1) - \Phi(-1) \approx 0.683$, the first
number of the 68-95-99.7 rule.

<details class="check"><summary><b>Check yourself:</b> for an exponential waiting time, is the chance of waiting
less than the mean equal to one half?</summary>
<b>No.</b> With rate $r$ the mean is $1/r$ and $P(X \le 1/r) = 1 - e^{-1} \approx 0.632$. The long right tail pulls
the mean above the median, so more than half of the waits are shorter than average. Pick "exponential" above and
drag $b$ to the mean to see it.</details>
