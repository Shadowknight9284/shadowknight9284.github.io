---
layout: project
title: "Pharma spatial"
description: "Promotion, prescribing and disease burden, from public data"
importance: 3
category: built
demo: https://shadowknight9284.github.io/pharma-spatial/
github: https://github.com/Shadowknight9284/pharma-spatial
---

Where do pharmaceutical companies promote, where do their products sell, and how do both line up with disease burden?
Public data only (Medicare prescribing and payments, CDC health measures, Census).

- A PostGIS pipeline linking about 18 GB of records a year to the prescriber and county level, and an interactive D3
  county map.
- An additive Gaussian process with local and regional Matérn kernels to separate where a county is from what it looks
  like, checked by cross-validation against a linear baseline.
