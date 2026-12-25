---
layout: project
title: "Hierarchical Bayesian NFL model"
description: "Weekly team strength as an AR(1) process; custom MCMC"
importance: 4
category: built
---

Solo course project, Advanced Simulation Methods for Finance (graduate), November to December 2025.

- Modeled all 272 games of the 2024-25 NFL regular season with a hierarchical AR(1) model of weekly team ability; wrote
  a vectorized, team-blocked MCMC sampler.
- Home-field advantage about 2 points across static, independent-weekly and AR(1) models; week-to-week persistence
  about 0.75. Wild Card win probabilities from 10,000 posterior-predictive simulations per game.
