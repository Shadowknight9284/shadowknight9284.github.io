---
layout: page
title: What a positive test really means
permalink: /learn/bayes/
description: Bayes' rule with a crowd of 1000 people. Notes by Nav, lesson 1 of 3 (pilot).
nav: false
---
{% include learn_widget_css.html %}

<p class="lesson-meta">Notes by Nav · probability · about 5 minutes · <a href="/learn/lln/">next: law of large numbers →</a></p>

**The question.** A test for a rare condition is 99% accurate. You test positive. How worried should you be?
Most people say "99%". The real answer can be closer to a coin flip.

**By the end** you can turn prevalence, sensitivity and specificity into the chance you actually have the
condition after a positive test, and say why rare conditions make positives unreliable.

### The idea
Three numbers describe the situation:
- **prevalence**: the share of people who have the condition;
- **sensitivity**: if you have it, the chance the test says positive;
- **specificity**: if you don't have it, the chance the test says negative.

What you want is the share of *positive tests* that come from people who really have it:

$$P(\text{sick} \mid +) = \frac{\text{true positives}}{\text{true positives} + \text{false positives}}
= \frac{p\,\text{sens}}{p\,\text{sens} + (1-p)(1-\text{spec})}.$$

The trap: when the condition is rare, the healthy group is huge, so even a small false-positive rate produces as
many false alarms as there are real cases.

### Try it
Each dot is a person. Red dots have the condition; big dots tested positive; blue dots are healthy people who
tested positive anyway.

<div class="lw" data-widget="bayes"></div>

### Worked example
Prevalence 1%, sensitivity 99%, specificity 99%, out of 1000 people: 10 have it and all 10 test positive (rounded);
of the 990 healthy people, 1% (about 10) test positive too. So a positive means 10 / 20 = **50%**, not 99%.

<details class="check"><summary><b>Check yourself:</b> keep sensitivity and specificity at 99% but make the condition
twice as common (2%). Does the chance after a positive go up or down? Predict, then try it above.</summary>
It goes <b>up</b>, to about 67%: 20 true positives against about 10 false ones. The test didn't change; the
crowd did. That's why the same test means more in a clinic (where many people have the condition) than in a
screening of everyone.</details>

<p class="lesson-meta">Source: my probability notes; the numbers here are computed live, the same way as in the
video. <a href="/learn/lln/">Next: why averages settle down →</a></p>
