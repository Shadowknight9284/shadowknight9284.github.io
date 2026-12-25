---
layout: project
title: "History-dependent multistate models of cascading failure"
description: "Graph-structured CTMCs whose rates depend on each parent's last transition"
importance: 1
category: research
github: https://github.com/Shadowknight9284/ectbn
---

With Prof. Michael LuValle (Statistics, Rutgers), September 2025 to present.

**In plain English:** a way to model failures in large systems with many components, where the full model is too big
to compute. The system is split into small units, and a failure in one unit changes the failure rates of its
neighbours. Tracking each component's most recent transition (the "enriched state") is far more compact than the joint
state of the whole system, and it still keeps the Markov property, so simulation and estimation stay tractable.

- Proposed and developed a graph-structured continuous-time Markov chain whose rates depend on each parent's most
  recent transition.
- Proved the enriched-state process is a time-homogeneous Markov chain; built an exact Gillespie simulator that avoids
  the joint state space.
- Studied identifiability and the existence of finite estimates under sparse data.
- Showed in simulation that a current-state model can return a precise but biased estimate when failure pathways
  differ; tested the estimators on a simulated 150-component network.
- Packaged the simulator and estimators as `ctmc_network`, a tested Python library whose examples are checked against
  analytical steady states. Manuscript in preparation (sole author).
