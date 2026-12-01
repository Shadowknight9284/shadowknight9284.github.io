#!/usr/bin/env python3
"""Turn the al-folio starter in ~/site-work/alfolio into Pranav's site (preview only; nothing is pushed).

Content sources, nothing invented: cv.tex in shadowknight9284.github.io (minus its "[Dates]" placeholders),
public repo descriptions on GitHub, and agent-orchestrator INVENTORY.md / the retrieval eval for the Lab page
(no IPs, hostnames, ports or keys). GPA uses the confirmed 3.82 (cv.tex says 3.84; flagged to Pranav).
"""
import pathlib
import re
import shutil

R = pathlib.Path.home() / "site-work/alfolio"
CUR = pathlib.Path.home() / "site-work/current"


def w(rel, text):
    p = R / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.lstrip("\n"))


# ---------- remove demo content ----------
for d in ("_posts", "_news", "_projects", "_books", "_teachings", "assets/jupyter", "assets/pdf"):
    shutil.rmtree(R / d, ignore_errors=True)
for f in ("about_einstein", "books", "dropdown", "news", "plugins", "profiles", "publications", "teaching"):
    (R / f"_pages/{f}.md").unlink(missing_ok=True)
for f in [*(R / "assets/img").glob("*.jpg"), *(R / "assets/img").glob("*.png")]:
    f.unlink()
(R / "_bibliography/papers.bib").write_text("")

# ---------- _config.yml ----------
c = (R / "_config.yml").read_text()
def cfg(key, val):
    global c
    c, n = re.subn(rf"(?m)^{key}:.*$", f"{key}: {val}", c, count=1)
    assert n, key
cfg("first_name", "Pranav")
cfg("middle_name", "")
cfg("last_name", "Tikkawar")
cfg("icon", "∑")
cfg("url", "https://shadowknight9284.github.io")
cfg("baseurl", '""')
cfg("blog_name", "Lab notebook")
cfg("enable_navbar_social", "true")
c = c.replace("  You can even add a little note about which of these is the best way to reach you.", "  Email is the best way to reach me.")
c = re.sub(r"(?ms)^description: >.*?(?=^footer_text:)",
           "description: >\n  Statistics, mathematics and computer science at Rutgers. Probabilistic models for spatio-temporal\n"
           "  data and networked systems, and the self-hosted lab I run my research tools on.\n\n", c, count=1)
c = re.sub(r"(?ms)^footer_text: >.*?(?=^\S)", "footer_text: >\n  Built with al-folio, hosted on GitHub Pages.\n\n", c, count=1)
i = c.index("\nexternal_sources:\n") + 1
j = c.index("\n# ----", i)  # next section header
c = c[:i] + "external_sources: []\n" + c[j:]
c = re.sub(r"(?m)^blog_description:.*$", "blog_description: Short notes on what I built, learned and worked on. Each entry is approved by me before it goes up.", c)
c = c.replace("  - jekyll-jupyter-notebook\n", "")
if "  - test/\n" not in c:
    c = c.replace("  - AGENTS.md\n", "  - AGENTS.md\n  - test/\n  - build_site.py\n", 1)
(R / "_config.yml").write_text(c)

# ---------- socials ----------
w("_data/socials.yml", """
# Shown as icons on the about page and in the navbar.
email: pt422@scarletmail.rutgers.edu
github_username: Shadowknight9284
linkedin_username: pranav-tikkawar
""")

# ---------- about ----------
w("_pages/about.md", """
---
layout: about
title: about
permalink: /
subtitle: Statistics · Mathematics · Computer Science · Data Science, Rutgers Honors College (B.S. May 2027)

profile:
  align: right
  image:
  image_circular: false
  more_info:

selected_papers: false
social: true

announcements:
  enabled: true
  scrollable: false
  limit: 5

latest_posts:
  enabled: false
---

I'm a senior at Rutgers studying computer science, mathematics, data science and statistics, and I'm applying to
statistics PhD programs for fall 2027.

My research is in probabilistic modeling. I'm developing a periodic Gaussian-process model for spatio-temporal data
with Markovian temporal structure, graph-based Markov models of how failures spread through networked mechanical
systems, and diffusion-based generative models for energy systems.

I work as a data analyst at Sanofi (marketing mix modeling, Bayesian time-series forecasting, and a chat interface
that lets analysts query Snowflake), and I lead AI and math research with Collins Aerospace through WPI, classifying
aviation safety reports with a BERT-based model.

I also run a small [lab](/lab/) at home: a self-hosted language model, a vector database of my notes, code and papers,
and a set of agents that help me run my research and my week, with tests that measure how well it works.

I'm president of the Rutgers Data Science Club and the Rutgers Poker Club. There's also an
[interactive résumé](/resume.html) on this site, written as a working LaTeX editor.
""")

# ---------- news ----------
for i, (date, text) in enumerate([
    ("2026-05-01", "Started as a Data Analyst at **Sanofi**: marketing mix modeling and Bayesian forecasting."),
    ("2026-04-01", "Became president of the **Rutgers Poker Club**."),
    ("2025-05-01", "Started leading AI/math research with **Collins Aerospace** through WPI."),
], 1):
    w(f"_news/announcement_{i}.md", f"---\nlayout: post\ndate: {date}\ninline: true\nrelated_posts: false\n---\n\n{text}\n")

# ---------- projects ----------
w("_pages/projects.md", (R / "_pages/projects.md").read_text() if False else """
---
layout: page
title: projects
permalink: /projects/
description: Research and things I've built. Each card links to details or code.
nav: true
nav_order: 3
display_categories: [research, built]
horizontal: false
---

<div class="projects">
{% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}"><h2 class="category">{{ category }}</h2></a>
  {% assign sorted_projects = site.projects | where: "category", category | sort: "importance" %}
  <div class="row row-cols-1 row-cols-md-3">
  {% for project in sorted_projects %}
    {% include projects.liquid %}
  {% endfor %}
  </div>
{% endfor %}
</div>
""")

PROJECTS = [
    ("research", 1, "Periodic spatio-temporal Gaussian processes", "Theory and inference for a 1D periodic GP with Markovian time structure", "", """
Research with a graduate faculty advisor, 2025 to present.

- Developing a 1D periodic Gaussian process model for spatio-temporal data with Markovian temporal structure and
  high-frequency spatial decay.
- Investigating the covariance structure and dependence properties of periodic spatio-temporal processes.
- Studying scalable inference and modeling strategies for structured statistical applications.
"""),
    ("research", 2, "Graph-based Markov failure models", "How local failures propagate through mechanical networks", "https://github.com/Shadowknight9284/ectbn", """
Research with a faculty mentor, July 2025 to present.

- Proposed a graph-based Markov model that classifies component operating states and conditionally updates
  neighboring failure rates when a component changes state.
- Modeled how local failures propagate through network structure to capture system-level reliability.
- Code: [ectbn](https://github.com/Shadowknight9284/ectbn), coupled continuous-time Markov chains with
  event-triggered enriched state.
"""),
    ("research", 3, "Diffusion models for energy systems", "Probabilistic generative models for structured forecasting", "", """
- Studying diffusion-based generative models for energy systems and structured forecasting tasks.
- Exploring how probabilistic generative modeling can capture uncertainty, temporal dependence and system constraints.
"""),
    ("research", 4, "Can a small LLM invert a matrix?", "LoRA fine-tuning on synthetic matrices, judged numerically", "https://github.com/Shadowknight9284/MatrixInvLLM", """
How accurately can a small LoRA-tuned language model output the inverse of a dense real matrix, and how does accuracy
change with matrix size and condition number?

- Generates random invertible matrices and trusted inverse targets with numerical linear algebra.
- Evaluates model outputs numerically, fine-tunes with LoRA, and compares performance before and after training.
- Code: [MatrixInvLLM](https://github.com/Shadowknight9284/MatrixInvLLM).
"""),
    ("research", 5, "Mathematics LLM data", "Synthetic reasoning tasks from 1,500+ papers and textbooks", "", """
Research with a faculty mentor, July 2024 to January 2025.

- Designed one-shot-style synthetic logic problems for math-focused LLM training from 1,500+ research papers and
  textbooks.
- Built pipelines that extract and restructure mathematical content into training examples.
- Explored data-efficient fine-tuning to improve mathematical reasoning.
"""),
    ("built", 1, "The lab", "Self-hosted LLM, hybrid search over my notes, and agents that draft (never send)", "/lab/", None),
    ("built", 2, "RUDegrees.com", "Degree planning for 550+ Rutgers students", "", """
Co-built, August 2024 to present.

- A full-stack platform on Rutgers Degree Navigator data that optimizes course selection for 550+ students.
- Scraped the full Degree Navigator catalog into a connected SQL database of degrees, courses and prerequisites.
"""),
    ("built", 3, "Pharma spatial", "Where pharma promotes, where products sell, and disease burden", "https://github.com/Shadowknight9284/pharma-spatial", """
Where pharma companies promote, where their products sell, and how both line up with disease burden: a
Postgres/PostGIS pipeline on CMS, CDC and Census public data, with an interactive county map.
Code: [pharma-spatial](https://github.com/Shadowknight9284/pharma-spatial).
"""),
    ("built", 4, "quote-gate", "Market-data aggregation with measured latency and failures", "https://github.com/Shadowknight9284/quote-gate", """
Synthetic market-data aggregation and routing with measured latency and failure behavior.
Code: [quote-gate](https://github.com/Shadowknight9284/quote-gate).
"""),
    ("built", 5, "Poker TrueSkill", "Bayesian player ratings from session log-returns", "", """
A Bayesian rating system for poker players. Unlike Elo or TrueSkill on win/loss outcomes, it updates each player's
skill from the continuous log-return of their sessions, so the size of a result matters, and it tracks uncertainty
in each rating as new sessions come in.
"""),
    ("built", 6, "Interactive résumé", "My résumé as a working LaTeX editor, written from scratch in JS", "/resume.html", None),
]
for cat, imp, title, desc, link, body in PROJECTS:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    fm = [f"layout: page", f"title: {title}", f"description: {desc}", f"importance: {imp}", f"category: {cat}"]
    if link and body is None:
        fm.append(f"redirect: {link}")
    elif link.startswith("http"):
        fm.append(f"github: {link}")
    w(f"_projects/{cat}-{imp}-{slug}.md", "---\n" + "\n".join(fm) + "\n---\n" + (body or ""))

# ---------- Lab page ----------
w("_pages/lab.md", """
---
layout: page
title: lab
permalink: /lab/
description: The self-hosted system I use for research and for running my week, and how I check that it works.
nav: true
nav_order: 2
---

I run a small lab at home on a few machines in a Proxmox cluster. Nothing in it is a hosted AI product: the language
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
""")

# ---------- blog = lab notebook ----------
b = (R / "_pages/blog.md").read_text()
b = re.sub(r"(?m)^nav: true", "nav: false", b)
(R / "_pages/blog.md").write_text(b)

# ---------- CV ----------
w("_pages/cv.md", """
---
layout: cv
permalink: /cv/
title: cv
nav: true
nav_order: 4
cv_format: rendercv
description: Also on this site as an interactive LaTeX résumé (link below).
toc:
  sidebar: left
---

[Open the interactive LaTeX résumé](/resume.html)
""")
w("_data/cv.yml", """
cv:
  name: Pranav Tikkawar
  label: Statistics, Mathematics, Computer Science and Data Science, Rutgers
  email: pt422@scarletmail.rutgers.edu
  location: New Brunswick, NJ
  image: ""
  summary: Senior at Rutgers Honors College applying to statistics PhD programs for fall 2027.

  social_networks:
    - network: GitHub
      username: Shadowknight9284
    - network: LinkedIn
      username: pranav-tikkawar

  sections:
    Education:
      - institution: Rutgers, The State University of New Jersey, Honors College
        location: New Brunswick, NJ
        area: Computer Science, Mathematics, Data Science, and Statistics
        studyType: B.S.
        end_date: 2027-05
        score: "GPA 3.82/4.00"
        highlights:
          - "Graduate coursework: Time Series Analysis, Stochastic Processes, Spatial Statistics, and Simulation Methods."

    Experience:
      - company: Sanofi
        position: Data Analyst
        location: Morristown, NJ
        start_date: 2026-05
        end_date: present
        highlights:
          - Build a marketing mix modeling pipeline for Wayrilz to estimate channel ROI and marginal response across key marketing tactics.
          - Design time-series forecasting pipelines for prescription and sales data using Bayesian and machine learning models.
          - Develop an internal tool that connects analysts to Snowflake through an AI-powered chat interface, reducing manual query time.
      - company: Collins Aerospace (via Worcester Polytechnic Institute)
        position: Lead AI/Math Research
        location: Worcester, MA
        start_date: 2025-05
        end_date: present
        highlights:
          - Developed a BERT-based LLM to classify aviation safety issues and surface targeted recommendations for mitigations.
          - Integrated NASA Aviation Safety Reporting System data into the training pipeline, exceeding prior research benchmarks by 22%.
      - company: Muni Health
        position: AI Researcher and Data Architect
        location: Remote
        start_date: 2024-07
        end_date: 2025-01
        highlights:
          - Deployed a LLaMA 3-based AI agent that boosted anomaly detection precision in client health data by 19%.
          - Led a 4-intern team to synthesize 400K+ public health records, increasing chatbot training data diversity by 35%.
      - company: MetroAnalytics
        position: Data Analyst
        location: Remote
        start_date: 2024-05
        end_date: 2024-08
        highlights:
          - Analyzed data for operational and safety-focused projects, identifying process bottlenecks and improvement opportunities.
          - Presented findings and recommendations that supported process improvement for clients.

    Research:
      - name: Theoretical Spatio-temporal Modeling
        summary: With a graduate faculty advisor.
        start_date: 2025
        end_date: present
        highlights:
          - Developing a 1D periodic Gaussian process model for spatio-temporal data with Markovian temporal structure and high-frequency spatial decay.
          - Investigating theoretical covariance structure and dependence properties for periodic spatio-temporal processes.
      - name: Graph-based Markov Failure Models in Mechanical Systems
        summary: With a faculty mentor.
        start_date: 2025-07
        end_date: present
        highlights:
          - Proposed a graph-based Markov model that classifies component operating states and conditionally updates neighboring failure rates based on state transitions.
      - name: Diffusion Models for Energy Systems
        highlights:
          - Studying diffusion-based generative models for energy systems and structured forecasting tasks.
      - name: Directed Research Program Presenter
        start_date: 2024-05
        end_date: 2025-04
        highlights:
          - Presented a talk on reproducing kernel Hilbert spaces, their use in nonparametric estimation, and techniques to empirically encode geometric structure in data.
      - name: Mathematics Large Language Model Research
        summary: With a faculty mentor.
        start_date: 2024-07
        end_date: 2025-01
        highlights:
          - Designed one-shot-style synthetic logical problem tasks for math-focused LLM training using 1,500+ research papers and textbooks.

    Projects:
      - name: RUDegrees.com
        start_date: 2024-08
        end_date: present
        highlights:
          - Co-built a full-stack platform using Rutgers Degree Navigator data that optimizes course selection for 550+ students.
      - name: Self-hosted LLM lab
        start_date: 2025-06
        end_date: present
        highlights:
          - Local 30B model, hybrid (vector + keyword) search with a reranker over ~19K chunks of my notes, code and papers, and draft-only agents; retrieval test at 83.6% top-5.
      - name: Poker TrueSkill Ranking System
        highlights:
          - Bayesian ratings for poker players from session log-returns, with uncertainty in each player's skill.

    Leadership:
      - name: President, Rutgers Data Science Club
        start_date: 2023-09
        end_date: present
        highlights:
          - Developed new marketing channels, teaching methods, and industry partnerships, driving a 30% increase in member retention.
      - name: President, Rutgers Poker Club
        start_date: 2026-04
        end_date: present
      - name: Road to Quantitative Finance Co-Head, Rutgers Quantitative Finance Club
        start_date: 2025-03
        end_date: present
        highlights:
          - Designed a program mentoring a cohort of freshmen toward competitive quant internships.

    Skills:
      - name: Languages
        keywords: "Python, R, SQL, C, C++, Java, MATLAB, JavaScript, LaTeX"
      - name: Libraries
        keywords: "PyTorch, TensorFlow, scikit-learn, pandas, NumPy, Hugging Face, Flask"
      - name: Tools
        keywords: "Git, Linux, Docker, Proxmox, Jupyter"
""")

# ---------- repositories ----------
w("_data/repositories.yml", """
github_users:
  - Shadowknight9284

github_repos:
  - Shadowknight9284/ectbn
  - Shadowknight9284/pharma-spatial
  - Shadowknight9284/quote-gate
  - Shadowknight9284/MatrixInvLLM
  - Shadowknight9284/StochasticFinance
  - Shadowknight9284/Math-Notes
  - Shadowknight9284/manim-math-animation
  - Shadowknight9284/factor-modeling-python-workshop
""")

# ---------- keep the current site's interactive résumé ----------
for f in ("resume.html", "cv.tex"):
    shutil.copy(CUR / f, R / f)
print("site content written")
