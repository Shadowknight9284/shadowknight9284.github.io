---
layout: project
title: "QuoteGate"
description: "Fail-safe simulated trading system; prize at HackRU Fall 2026"
importance: 2
category: built
github: https://github.com/Shadowknight9284/quote-gate
---

HackRU Fall 2026, prize winner in the Lucera Trading Systems Challenge track. Two-person team; I led ideation, system
design and development, hardware setup and strategy.

- Simulated quote aggregation and order routing that refuses stale prices, halts on unknown order outcomes and
  reconciles every fill; 224 automated tests.
- Showed an order-book-imbalance signal is real (hit rate 0.633 vs. 0.502 under a null) but unprofitable after spread
  and fees across 30 seeded runs.
