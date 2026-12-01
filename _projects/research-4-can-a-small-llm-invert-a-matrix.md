---
layout: page
title: Can a small LLM invert a matrix?
description: LoRA fine-tuning on synthetic matrices, judged numerically
importance: 4
category: research
github: https://github.com/Shadowknight9284/MatrixInvLLM
---

How accurately can a small LoRA-tuned language model output the inverse of a dense real matrix, and how does accuracy
change with matrix size and condition number?

- Generates random invertible matrices and trusted inverse targets with numerical linear algebra.
- Evaluates model outputs numerically, fine-tunes with LoRA, and compares performance before and after training.
- Code: [MatrixInvLLM](https://github.com/Shadowknight9284/MatrixInvLLM).
