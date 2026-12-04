---
layout: page
title: How much does a series remember?
permalink: /learn/acf/
description: Autocorrelation for time series: sample ACF vs the true ACF for white noise, AR(1), MA(1), and why a random walk has none. Notes by Nav.
nav: false
---
{% include learn_widget_css.html %}

<p class="lesson-meta">Notes by Nav · time series · about 7 minutes · <a href="/learn/coverage/">← confidence intervals</a></p>

**The question.** Today's value of a series is often related to yesterday's. How do you measure that memory, and
how do you tell real memory from noise?

**By the end** you can read an ACF plot, compute the autocorrelations of AR(1) and MA(1) models, and say why a
random walk has no ACF.

### The idea
For a stationary series (its mean and the way it co-varies with itself don't change over time) the
**autocorrelation at lag $h$** is

$$\rho(h) = \frac{\operatorname{Cov}(X_{t+h}, X_t)}{\operatorname{Var}(X_t)}, \qquad \rho(0) = 1.$$

From data $x_1, \dots, x_n$ we estimate it with the **sample ACF**
$\hat\rho(h) = \hat\gamma(h)/\hat\gamma(0)$, where
$\hat\gamma(h) = \frac1n \sum_{t=1}^{n-h} (x_{t+h} - \bar x)(x_t - \bar x)$.

| model | definition | $\rho(h)$ |
|---|---|---|
| white noise | $X_t = Z_t$ | $0$ for $h \ge 1$ |
| AR(1) | $X_t = \phi X_{t-1} + Z_t$, $\lvert\phi\rvert < 1$ | $\phi^h$: decays geometrically |
| MA(1) | $X_t = Z_t + \theta Z_{t-1}$ | $\frac{\theta}{1+\theta^2}$ at $h = 1$, then $0$ |

For white noise, $\hat\rho(h)$ is roughly normal with standard deviation $1/\sqrt n$, so about 95% of the bars fall
inside **$\pm 1.96/\sqrt n$**. Bars well outside that band are evidence of real dependence.

### Try it
Top: one simulated path. Bottom: its sample ACF (bars), the model's true ACF (red dots) and the $\pm 1.96/\sqrt n$
band. Try AR(1) with $\phi$ near 1, then a negative $\phi$, then MA(1), then the random walk.

<div class="lw" data-widget="acf"></div>

### Worked example
AR(1) with $\phi = 0.7$: $\rho(1) = 0.7$, $\rho(2) = 0.49$, $\rho(3) = 0.343$, each lag multiplies by $0.7$.
MA(1) with $\theta = 0.8$: $\rho(1) = 0.8 / 1.64 \approx 0.488$ and every later lag is exactly $0$: an MA(1) remembers
one step and then forgets completely. That sharp cut-off versus a geometric decay is how the ACF tells the two apart.

A **random walk** $S_t = S_{t-1} + Z_t$ has $\operatorname{Var}(S_t) = t\sigma^2$, which grows with $t$: it isn't
stationary, so $\rho(h)$ isn't defined. Its sample ACF still computes, and it decays very slowly. In real data that
slow decay is the sign to difference the series first.

<details class="check"><summary><b>Check yourself:</b> can an MA(1) process have lag-1 autocorrelation 0.7?</summary>
<b>No.</b> $\theta/(1+\theta^2)$ is at most $1/2$ (at $\theta = 1$) and at least $-1/2$, since
$1 + \theta^2 - 2\theta = (1-\theta)^2 \ge 0$. A lag-1 autocorrelation of 0.7 with nothing after it can't come from
an MA(1). Slide $\theta$ above and watch the first red dot never pass 0.5.</details>
