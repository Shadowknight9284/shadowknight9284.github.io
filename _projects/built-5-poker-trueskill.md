---
layout: page
title: Poker TrueSkill
description: Bayesian player ratings from session log-returns
importance: 5
category: built
---

A Bayesian rating system for poker players. Unlike Elo or TrueSkill on win/loss outcomes, it updates each player's
skill from the continuous log-return of their sessions, so the size of a result matters, and it tracks uncertainty
in each rating as new sessions come in.
