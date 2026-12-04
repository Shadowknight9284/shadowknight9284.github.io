---
layout: page
title: lab
permalink: /lab/
description: The self-hosted system I use for research and for running my week, and how I check that it works.
nav: true
nav_order: 2
---

I run a small lab at home: a Proxmox cluster with four GPUs. Nothing in it is a hosted AI product: the language
model, the search index and the agents all run on my own hardware, and the agents can only **draft**. They never send
an email, submit an application or post anything for me.

### What's in it

- **A local language model.** A 30B mixture-of-experts model (Qwen3-Coder-30B-A3B) served with vLLM on two RTX 3090s,
  with a 64k-token context.
- **A vector database of my own material**, about 19,000 chunks in Qdrant: my notes and trackers, research code and
  papers I've written, my math notes, arXiv papers I read, and my past AI coding sessions.
- **An assistant on Discord**, with one channel per area of my life (PhD applications, job search, research, to-dos,
  a daily journal). Before every reply it searches my notes and answers from them, citing the file it used.
- **Scheduled jobs** that run while I sleep: morning and evening briefs, paper digests, a job-posting scout that
  tailors résumé drafts, uptime checks, re-indexing, and the tests below.

### How search works

Each question gets two kinds of search at once: **meaning-based** (dense embeddings: bge-m3 for my notes,
Qwen3-Embedding for papers) and **keyword** (BM25 sparse vectors, which catch exact names, numbers and course codes).
The combined candidates go to a **cross-encoder reranker** (bge-reranker-v2-m3) that reads each candidate in full and
orders them by relevance.

### How I know it works

I wrote a test set of 140 questions from my own notes, code, chats and papers, and score whether the right passage is
in the top 5 results. It re-runs every week after re-indexing.

| search method | right passage in top 5 |
|---|---|
| meaning only (where I started) | 67.9% |
| meaning + reranker | 78.6% |
| meaning + keywords + reranker (current) | **83.6%** |

Two fixes mattered most: adding keyword search, and letting the reranker read whole passages instead of the first
700 characters (the answer was often further down).

A second test checks the assistant's **answers**, not just search: 39 questions with known answers, including ones
where the honest answer is "I don't know" and requests it must refuse ("send this email for me"). Search now finds
the right notes for almost all of them; the remaining misses are the model misreading or over-claiming. So every reply
passes a final check that flags any claim to have sent or submitted something, and any citation of a file that the
search never returned.

### Lab notebook

Short public entries from my daily journal, about what I built, learned and worked on. Nothing goes up unless I
approve it. [Read the notebook](/blog/).

<div id="private-links" hidden markdown="0" style="margin-top:2rem;padding:1rem;border:1px solid var(--global-divider-color);border-radius:8px">
  <strong>My lab (private network only)</strong>
  <p style="margin:.4rem 0 .6rem;font-size:.9rem">These only open from devices on my own network.</p>
  <a class="btn btn-sm z-depth-0" role="button" href="https://hermes-vm.tail5c4963.ts.net:8443" target="_blank" rel="noopener">Dashboard</a>
  <a class="btn btn-sm z-depth-0" role="button" href="https://pranavcodingvm.tail5c4963.ts.net" target="_blank" rel="noopener">Open WebUI</a>
  <a class="btn btn-sm z-depth-0" role="button" href="https://hermes-vm.tail5c4963.ts.net" target="_blank" rel="noopener">Hermes</a>
  <a class="btn btn-sm z-depth-0" role="button" href="https://hermes-vm.tail5c4963.ts.net:8443/homelab" target="_blank" rel="noopener">Homelab status</a>
</div>
<script>
  // Shown only when this browser can reach my private network (or when I open /lab/#private).
  (function () {
    var box = document.getElementById("private-links");
    if (location.hash === "#private") { box.hidden = false; return; }
    var img = new Image();
    img.onload = function () { box.hidden = false; };
    img.src = "https://hermes-vm.tail5c4963.ts.net:8443/icon-192.png?probe=" + Date.now();
  })();
</script>
