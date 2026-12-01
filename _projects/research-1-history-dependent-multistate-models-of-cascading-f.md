---
layout: page
title: "History-dependent multistate models of cascading failure"
description: "Graph-structured CTMCs whose rates depend on each parent's last transition"
importance: 1
category: research
github: https://github.com/Shadowknight9284/ectbn
---

With Prof. Michael LuValle (Statistics, Rutgers), September 2025 to present.

- Proposed and developed a graph-structured continuous-time Markov chain whose rates depend on each parent's most
  recent transition.
- Proved the enriched-state process is a time-homogeneous Markov chain; built an exact Gillespie simulator that avoids
  the joint state space.
- Studied identifiability and the existence of finite estimates under sparse data.
- Showed in simulation that a current-state model can return a precise but biased estimate when failure pathways
  differ; tested the estimators on a simulated 150-component network.
- Packaged the simulator and estimators as `ctmc_network`, a tested Python library whose examples are checked against
  analytical steady states. Manuscript in preparation (sole author).
