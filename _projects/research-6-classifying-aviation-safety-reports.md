---
layout: project
title: "Classifying aviation safety reports"
description: "LoRA-tuned SafeAeroBERT on 184,368 NASA ASRS narratives"
importance: 6
category: research
---

NSF REU at Worcester Polytechnic Institute, sponsored by Collins Aerospace, May to October 2025.

- Led a four-student team: proposed the direction, sourced the data, and managed tasks and sponsor meetings.
- Designed the model architecture; shared the scraping and training with the team. First author of the manuscript.

**Data.** A TypeScript + Playwright crawler over NASA's ASRS Query Wizard collected monthly exports from January 1988 to
December 2024: 184,368 narratives after cleaning, each tagged with any of four labels (Human Factors 56%, Aircraft 26%,
Procedure 14%, Weather 5%), split 70/15/15.

**Model.** SafeAeroBERT (BERT-base, about 110M parameters) with LoRA adapters on the attention query and value
matrices (rank 4-32) and a 4-way multi-label head trained with binary cross-entropy; 5-fold cross-validation with a
random search of 20 configurations per fold, on WPI's Turing HPC cluster.

**Results.** Subset accuracy 0.79, micro-F1 0.80, macro-F1 0.72. Per label: Human Factors 0.85, Aircraft 0.83,
Weather 0.62, Procedure 0.57; the rare labels are the hard part.

Supported by NSF grant DMS-2244306 (WPI REU in Industrial Mathematics and Statistics).
