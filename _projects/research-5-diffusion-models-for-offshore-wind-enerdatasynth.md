---
layout: project
title: "Diffusion models for offshore wind (enerdatasynth)"
description: "Synthetic 24-hour wind profiles at 5-minute resolution"
importance: 5
category: research
github: https://github.com/ropes-lab/enerdatasynth
---

With Prof. Robert Mieth (ROPES Lab), May to November 2026.

- Built a conditional denoising diffusion model generating synthetic 24-hour offshore wind profiles at 5-minute
  resolution.
- Compared four denoising networks (MLP, dilated CNN, two Transformers); the dilated CNN best reproduced observed
  autocorrelation.
- Built the wind module of [enerdatasynth](https://github.com/ropes-lab/enerdatasynth), submitted to IEEE PES General
  Meeting 2027 (second author); presented it at ROPES Lab group meetings.

**How it was judged.** The dilated CNN was the most consistent model and best matched the autocorrelation and other
temporal statistics of real profiles. Classifying low vs high wind regimes from the generated data reached 0.59-0.80
accuracy against a 0.25 base rate. An honest finding from the paper: on distributional fidelity a simple climatology
baseline still beats every generator preset (Wasserstein-1 of 0.15-0.25 m/s vs 1.0-2.4 m/s), which is where the next
version needs to improve.
