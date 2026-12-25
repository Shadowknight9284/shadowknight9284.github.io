#!/usr/bin/env python3
"""Second stage after build_site.py: rewrite the site content from Pranav's final CV (cv_master.tex, 2026-11-30).

Every fact here comes from cv_master.tex; nothing else is added. The phone number stays only where Pranav put it
(cv.tex and the interactive résumé), not on the generated pages.
"""
import pathlib
import re
import shutil
import subprocess

W = pathlib.Path.home() / "site-work"
R = W / "alfolio"
CV = (W / "cv_master.tex").read_text()


def w(rel, text):
    p = R / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.lstrip("\n"))


# ---------- the CV itself, and the interactive résumé's cv.tex seed ----------
(R / "cv.tex").write_text(CV)
body = CV[CV.index("\\begin{document}"):CV.index("\\end{document}") + len("\\end{document}")]
pubs = re.search(r"\\begin\{enumerate\}.*?\n(.*?)\\end\{enumerate\}", body, re.S)
items = re.findall(r"\\item \\small\{(.*?)\}\n", pubs.group(1), re.S)
body = body.replace(pubs.group(0), "\\resumeItemListStart\n" + "".join(
    f"  \\resumeItem{{[{i}] {t}}}\n" for i, t in enumerate(items, 1)) + "\\resumeItemListEnd")
body = body.replace("\\'e", "é").replace("\\small\\textit", "\\textit")
seed = ("%-------------------------\n% Pranav Tikkawar — cv.tex\n% Edit anything on the left, then hit Recompile.\n"
        "%-------------------------\n\\documentclass[letterpaper,10pt]{article}\n" + body + "\n")
h = (R / "resume-editor.html").read_text()
a = h.index('<script type="text/plain" id="seed-cv">') + len('<script type="text/plain" id="seed-cv">')
b = h.index("</script>", a)
(R / "resume-editor.html").write_text(h[:a] + "\n" + seed + h[b:])

# ---------- config: name highlighting in publications, email ----------
c = (R / "_config.yml").read_text()
c = c.replace("  last_name: [Einstein]\n  first_name: [Albert, A.]", "  last_name: [Tikkawar]\n  first_name: [Pranav, P.]")
(R / "_config.yml").write_text(c)
s = (R / "_data/socials.yml").read_text().replace("pt422@scarletmail.rutgers.edu", "pranavtikkawar@gmail.com")
(R / "_data/socials.yml").write_text(s)

# ---------- about ----------
w("_pages/about.md", """
---
layout: about
title: about
permalink: /
subtitle: Statistics · Mathematics · Computer Science · Data Science, Rutgers Honors College (expected May 2027)

profile:
  align: right
  image: prof_pic.jpg
  image_circular: false
  more_info:

selected_papers: true
social: true

announcements:
  enabled: true
  scrollable: true
  limit: 6

latest_posts:
  enabled: false
---

I'm a senior in the Rutgers Honors College studying computer science, mathematics, data science and statistics,
applying to PhD programs in statistics and operations research for fall 2027. My research interests are
**spatio-temporal statistics, stochastic processes on networks, and statistics for energy systems**.

With Prof. Michael LuValle I develop **history-dependent multistate models of cascading failure**: graph-structured
continuous-time Markov chains whose rates depend on each parent's most recent transition, with an exact simulator
and estimators packaged as a tested Python library. My honors thesis, co-advised by Profs. LuValle and Robert Mieth,
takes these models from simulation to real power-grid data. With Prof. Michael Stein I'm leading a study of
**three-dimensional interpolation of offshore wind** off New Jersey, and with Prof. Mieth I built the wind module of
**enerdatasynth**, a conditional diffusion framework for synthetic energy profiles (submitted to IEEE PES GM 2027).

Before that: an NSF REU at WPI sponsored by Collins Aerospace (multi-label classification of aviation safety reports
with a LoRA-tuned SafeAeroBERT), and an advanced analytics internship at Sanofi (Bayesian marketing mix models and a
Gaussian-process tool for IQVIA data).

I also run a small [lab](/lab/) at home: a self-hosted language model, a search index over my notes, code and
papers, and agents that help me run my research and my week, with tests that measure how well it works.

I'm president of the Rutgers Data Science Club and the Rutgers Poker Club, and this fall I'm teaching a first-year
data science seminar as a FIGS peer instructor. There's also an [interactive résumé](/resume.html) on this site,
written as a working LaTeX editor.
""")

# ---------- news (month precision only, as on the CV) ----------
shutil.rmtree(R / "_news", ignore_errors=True)
for i, (date, text) in enumerate([
    ("2026-11-01", "Submitted **enerdatasynth**, a conditional diffusion framework for synthetic energy resource profiles, to IEEE PES General Meeting 2027 (with S. Sharma, M. Ghazanfariharandi and R. Mieth)."),
    ("2026-10-01", "**QuoteGate** won a prize in the Lucera Trading Systems Challenge at HackRU Fall 2026."),
    ("2026-09-01", "Started my **honors thesis** on cascading failures in power grids, co-advised by Profs. Michael LuValle and Robert Mieth, and a study of offshore wind with Prof. Michael Stein."),
    ("2026-05-01", "Started as an **Advanced Analytics Intern at Sanofi** (through August)."),
    ("2025-05-01", "**NSF REU** at Worcester Polytechnic Institute, sponsored by Collins Aerospace."),
], 1):
    w(f"_news/announcement_{i}.md", f"---\nlayout: post\ndate: {date}\ninline: true\nrelated_posts: false\n---\n\n{text}\n")

# ---------- publications ----------
w("_bibliography/papers.bib", r"""
@unpublished{sharma2026enerdatasynth,
  abbr      = {IEEE PES GM},
  title     = {enerdatasynth: An Extensible Conditional Diffusion Framework for Synthetic Energy Resource Profiles},
  author    = {Sharma, S. and Tikkawar, P. and Ghazanfariharandi, M. and Mieth, R.},
  note      = {Submitted to IEEE PES General Meeting 2027},
  year      = {2026},
  month     = nov,
  code      = {https://github.com/ropes-lab/enerdatasynth},
  selected  = {true}
}

@unpublished{tikkawar2025safeaerobert,
  abbr     = {NSF REU},
  title    = {Multi-Label Classification of Aircraft Safety and Reliability Reports via SafeAeroBERT with Low-Rank Adaptation},
  author   = {Tikkawar, P. and Legkodimov, A. and Park, E. and Rocha Jayasinha, A. E. and Cao, G. and Zheng, H. and Khalil, Y. F. and Zou, J.},
  note     = {Manuscript (NSF REU, Worcester Polytechnic Institute)},
  year     = {2025},
  selected = {true}
}

@unpublished{tikkawar2026multistate,
  abbr     = {In prep.},
  title    = {History-Dependent Multistate Models of Cascading Failure},
  author   = {Tikkawar, P.},
  note     = {Sole-author manuscript in preparation},
  year     = {2026},
  selected = {true}
}
""")
pub = subprocess.run(["git", "-C", str(R), "show", "HEAD:_pages/publications.md"], capture_output=True, text=True).stdout
pub = pub.replace("description: publications by categories in reversed chronological order. generated by jekyll-scholar.",
                  "description: Papers and manuscripts, newest first.").replace("nav_order: 2", "nav_order: 3")
pub = re.sub(r"<!-- Bibsearch Feature -->\s*\{% include bib_search.liquid %\}\s*", "", pub)
w("_pages/publications.md", pub)

# ---------- projects ----------
shutil.rmtree(R / "_projects", ignore_errors=True)
P = [
    ("research", 1, "History-dependent multistate models of cascading failure", "Graph-structured CTMCs whose rates depend on each parent's last transition", "https://github.com/Shadowknight9284/ectbn", """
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
"""),
    ("research", 2, "Honors thesis: cascading failures in power grids", "Taking the multistate models to real grid data", "", """
Co-advised by Profs. Michael LuValle (Statistics) and Robert Mieth (Industrial & Systems Engineering), September 2026
to May 2027.

**The question:** can a large energy grid be modeled with the history-dependent cascading-failure framework?

- The applied counterpart of the multistate-model research: from simulation to real power-grid data on coupled
  failures and load.
- Developing likelihood-based estimators (closed-form, Poisson regression, Firth, Bayesian) for the history-dependent
  models and fitting them to PJM load data.
- Two-semester interdisciplinary honors thesis with a written thesis, oral defense and public presentation (April 2027).
"""),
    ("research", 3, "Spatial statistics of offshore wind", "3D interpolation of hub-height wind off New Jersey", "", """
With Prof. Michael Stein (Statistics, Rutgers), September 2026 to present.

- Proposed and am leading a study of three-dimensional interpolation of hub-height wind off New Jersey using NREL
  NOW-23.
- Built a reproducible NOW-23 pipeline (2 km, 5-minute, 2015-2020); fitting Matérn and power-law kriging by REML under
  fixed-domain asymptotics.
- Developing a method to reconstruct rotor-layer (100-300 m) wind from a dense 100 m map plus sparse vertical profiles.

**Why it matters:** offshore turbines sweep roughly 100-300 m, but dense wind maps exist mostly at a single height. I
share code, short talks and written reports with Prof. Stein as the method develops.
"""),
    ("research", 4, "Gaussian processes on compact manifolds", "Matérn fields on spheres, tori and lattices via SPDEs", "", """
With Prof. Michael Stein, May to September 2026.

- Worked out the theory for fitting GPs on compact manifolds (sphere, torus, lattices) via the SPDE form of Matérn
  fields.
- Proposed empirical Bayesian kriging on local subsets to specify the Matérn model; wrote the first theory and code.

The results so far are theoretical; this work fed directly into the offshore wind study.
"""),
    ("research", 5, "Diffusion models for offshore wind (enerdatasynth)", "Synthetic 24-hour wind profiles at 5-minute resolution", "https://github.com/ropes-lab/enerdatasynth", """
With Prof. Robert Mieth (ROPES Lab), May to November 2026.

- Built a conditional denoising diffusion model generating synthetic 24-hour offshore wind profiles at 5-minute
  resolution.
- Compared four denoising networks (MLP, dilated CNN, two Transformers); the dilated CNN best reproduced observed
  autocorrelation.
- Built the wind module of [enerdatasynth](https://github.com/ropes-lab/enerdatasynth), submitted to IEEE PES General
  Meeting 2027 (second author); presented it at ROPES Lab group meetings.

**How it was judged.** The dilated CNN was the most consistent model and best matched the autocorrelation and other
temporal statistics of real profiles. Classifying low vs high wind regimes from the generated data reached 0.59-0.80
accuracy against a 0.25 base rate. An honest finding from the paper: on distributional fidelity a simple climatology
baseline still beats every generator preset (Wasserstein-1 of 0.15-0.25 m/s vs 1.0-2.4 m/s), which is where the next
version needs to improve.
"""),
    ("research", 6, "Classifying aviation safety reports", "LoRA-tuned SafeAeroBERT on 184,368 NASA ASRS narratives", "", """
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
"""),
    ("research", 7, "Mathematics LLM research", "Synthetic logic problems from textbooks and arXiv LaTeX", "", """
With Prof. Ayush Khaitan (Mathematics, Rutgers), July 2024 to January 2025.

- Built a parsing pipeline that turned probability textbooks and arXiv LaTeX into synthetic logic problems, plus a
  second generator for simple math and logic questions; fine-tuned a Llama 3 model on the combined data.
"""),
    ("built", 1, "The lab", "Self-hosted LLM, hybrid search over my notes, agents that draft (never send)", "/lab/", None),
    ("built", 2, "QuoteGate", "Fail-safe simulated trading system; prize at HackRU Fall 2026", "https://github.com/Shadowknight9284/quote-gate", """
HackRU Fall 2026, prize winner in the Lucera Trading Systems Challenge track. Two-person team; I led ideation, system
design and development, hardware setup and strategy.

- Simulated quote aggregation and order routing that refuses stale prices, halts on unknown order outcomes and
  reconciles every fill; 224 automated tests.
- Showed an order-book-imbalance signal is real (hit rate 0.633 vs. 0.502 under a null) but unprofitable after spread
  and fees across 30 seeded runs.
"""),
    ("built", 3, "Pharma spatial", "Promotion, prescribing and disease burden, from public data", "https://github.com/Shadowknight9284/pharma-spatial", """
Where do pharmaceutical companies promote, where do their products sell, and how do both line up with disease burden?
Public data only (Medicare prescribing and payments, CDC health measures, Census).

- A PostGIS pipeline linking about 18 GB of records a year to the prescriber and county level, and an interactive D3
  county map.
- An additive Gaussian process with local and regional Matérn kernels to separate where a county is from what it looks
  like, checked by cross-validation against a linear baseline.
"""),
    ("built", 4, "Hierarchical Bayesian NFL model", "Weekly team strength as an AR(1) process; custom MCMC", "", """
Solo course project, Advanced Simulation Methods for Finance (graduate), November to December 2025.

- Modeled all 272 games of the 2024-25 NFL regular season with a hierarchical AR(1) model of weekly team ability; wrote
  a vectorized, team-blocked MCMC sampler.
- Home-field advantage about 2 points across static, independent-weekly and AR(1) models; week-to-week persistence
  about 0.75. Wild Card win probabilities from 10,000 posterior-predictive simulations per game.
"""),
    ("built", 5, "Probabilistic stock-price forecasting", "Fractional Brownian motion, XGBoost and KDE intervals", "https://github.com/Shadowknight9284/Intro_DS_Final_Project", """
Group final project I directed (CS 439, Introduction to Data Science). Four stages: volatility and mean-reversion
estimation, fractional Brownian motion path simulation, XGBoost trained on synthetic plus real data, and Monte Carlo
with kernel density estimates for forecast intervals.
"""),
    ("built", 6, "Poker TrueSkill", "Bayesian ratings for multiplayer card games", "", """
A Bayesian TrueSkill rating system for multiplayer card games, tested on synthetic data and being adapted to rank
entrants in the Rutgers Poker Club's poker-bot competition, which I organize.
"""),
    ("built", 7, "RUDegrees.com", "Degree planning used by 550+ Rutgers students", "", """
Co-created with Yash Nishikant: a degree-planning website used by 550+ Rutgers students, built by parsing degree
requirements into a database.
"""),
    ("built", 8, "Can a small LLM invert a matrix?", "LoRA fine-tuning on synthetic matrices, judged numerically", "https://github.com/Shadowknight9284/MatrixInvLLM", """
How accurately can a small LoRA-tuned language model output the inverse of a dense real matrix, and how does accuracy
change with matrix size and condition number? Code: [MatrixInvLLM](https://github.com/Shadowknight9284/MatrixInvLLM).
"""),
    ("built", 9, "Interactive résumé", "My résumé as a working LaTeX editor, written from scratch in JS", "/resume.html", None),
]
for cat, imp, title, desc, link, body in P:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:50]
    fm = ["layout: page", f'title: "{title}"', f'description: "{desc}"', f"importance: {imp}", f"category: {cat}"]
    if link and body is None:
        fm.append(f"redirect: {link}")
    elif link.startswith("http"):
        fm.append(f"github: {link}")
    w(f"_projects/{cat}-{imp}-{slug}.md", "---\n" + "\n".join(fm) + "\n---\n" + (body or ""))

# ---------- CV page data ----------
w("_data/cv.yml", """
cv:
  name: Pranav Tikkawar
  label: "Research interests: spatio-temporal statistics, stochastic processes on networks, statistics for energy systems"
  email: pranavtikkawar@gmail.com
  location: New Brunswick, NJ
  image: ""
  summary: Senior in the Rutgers Honors College applying to statistics and operations research PhD programs for fall 2027.

  social_networks:
    - network: GitHub
      username: Shadowknight9284
    - network: LinkedIn
      username: pranav-tikkawar

  sections:
    Education:
      - institution: Rutgers, The State University of New Jersey, Honors College
        location: New Brunswick, NJ
        area: Computer Science, Mathematics, and Data Science (B.S.); Statistics (B.A.)
        studyType: B.S. and B.A.
        end_date: 2027-05
        highlights:
          - "GPA 3.82/4.00. Expected May 2027."
          - "Graduate coursework: Advanced Time Series Analysis (Prof. Han Xiao), Stochastic Processes, Advanced Spatial Statistics (Prof. Michael Stein), Advanced Simulation Methods for Finance."
          - "In progress (Fall 2026): Advanced Theory of Statistics I, Advanced Applied Statistics I, Mathematical Analysis."
          - "Honors: Rutgers Honors College Scholarship; Dean's List (all semesters); NSF REU (Summer 2025); Prize, Lucera Trading Systems Challenge, HackRU Fall 2026; Directed Reading Program (all three terms)."

    Publications:
      - title: "enerdatasynth: An Extensible Conditional Diffusion Framework for Synthetic Energy Resource Profiles"
        authors: ["S. Sharma", "*P. Tikkawar*", "M. Ghazanfariharandi", "R. Mieth"]
        journal: Submitted to IEEE PES General Meeting 2027
        date: 2026-11
      - title: "Multi-Label Classification of Aircraft Safety and Reliability Reports via SafeAeroBERT with Low-Rank Adaptation"
        authors: ["*P. Tikkawar*", "A. Legkodimov", "E. Park", "A. E. Rocha Jayasinha", "G. Cao", "H. Zheng", "Y. F. Khalil", "J. Zou"]
        journal: Manuscript (NSF REU, WPI)
        date: 2025
      - title: "History-Dependent Multistate Models of Cascading Failure"
        authors: ["*P. Tikkawar*"]
        journal: Sole-author manuscript in preparation

    Research:
      - name: History-Dependent Multistate Models of Cascading Failure
        summary: Advisor Prof. Michael LuValle, Department of Statistics, Rutgers University
        start_date: 2025-09
        end_date: present
        highlights:
          - Proposed and developed a graph-structured continuous-time Markov chain whose rates depend on each parent's most recent transition.
          - Proved the enriched-state process is a time-homogeneous Markov chain; built an exact Gillespie simulator that avoids the joint state space.
          - Studied identifiability and the existence of finite estimates under sparse data.
          - Showed in simulation that a current-state model can return a precise but biased estimate when failure pathways differ; tested the estimators on a simulated 150-component network.
          - Packaged the simulator and estimators as ctmc_network, a tested Python library whose examples are checked against analytical steady states.
      - name: "Honors Thesis: Cascading Failures in Power Grids"
        summary: Advisors Profs. Michael LuValle (Statistics) and Robert Mieth (Industrial & Systems Engineering)
        start_date: 2026-09
        end_date: 2027-05
        highlights:
          - "Applied counterpart of the multistate-model research: taking the models from simulation to real power-grid data on coupled failures and load."
          - Developing likelihood-based estimators (closed-form, Poisson regression, Firth, Bayesian) for the history-dependent models and fitting them to PJM load data this semester.
          - Two-semester Interdisciplinary Honors Thesis co-advised across statistics and engineering, with a written thesis, oral defense, and public presentation (April 2027).
      - name: Spatial Statistics of Offshore Wind
        summary: Advisor Prof. Michael Stein, Department of Statistics, Rutgers University
        start_date: 2026-09
        end_date: present
        highlights:
          - Proposed and am leading a study of three-dimensional interpolation of hub-height wind off New Jersey using NREL NOW-23.
          - Built a reproducible NOW-23 pipeline (2 km, 5-minute, 2015-2020); fitting Matérn and power-law kriging by REML under fixed-domain asymptotics.
          - Developing a method to reconstruct rotor-layer (100-300 m) wind from a dense 100 m map plus sparse vertical profiles.
      - name: Gaussian Processes on Compact Manifolds
        summary: Advisor Prof. Michael Stein, Department of Statistics, Rutgers University
        start_date: 2026-05
        end_date: 2026-09
        highlights:
          - Worked out the theory for fitting GPs on compact manifolds (sphere, torus, lattices) via the SPDE form of Matérn fields.
          - Proposed empirical Bayesian kriging on local subsets to specify the Matérn model; wrote the first theory and code.
      - name: Diffusion Models for Offshore Wind Data
        summary: Advisor Prof. Robert Mieth, Industrial & Systems Engineering, Rutgers University
        start_date: 2026-05
        end_date: 2026-11
        highlights:
          - Built a conditional denoising diffusion model generating synthetic 24-hour offshore wind profiles at 5-minute resolution.
          - Compared four denoising networks (MLP, dilated CNN, two Transformers); the dilated CNN best reproduced observed autocorrelation.
          - Led the wind-data component of a joint project with Sonakshi Sharma (PJM load data); helped write the paper in fall 2026.
          - Built the wind module of enerdatasynth, the open-source package in publication 1 (second author).
      - name: Multi-Label Classification of Aviation Safety Reports
        summary: NSF REU, Worcester Polytechnic Institute; sponsored by Collins Aerospace
        start_date: 2025-05
        end_date: 2025-10
        highlights:
          - "Led a four-student team: proposed the direction, sourced the data, and managed tasks and sponsor meetings."
          - Designed the model architecture, a LoRA-fine-tuned SafeAeroBERT (5-fold CV; micro-F1 0.80, subset accuracy 0.79), and shared the scraping and training on 184,368 NASA ASRS narratives (1988-2024); continued after the program to finish the manuscript as first author.
      - name: Mathematics Large Language Model Research
        summary: Advisor Prof. Ayush Khaitan, Department of Mathematics, Rutgers University
        start_date: 2024-07
        end_date: 2025-01
        highlights:
          - Built a parsing pipeline that turned probability textbooks and arXiv LaTeX into synthetic logic problems.
          - Built a second generator for simple math and logic questions to broaden the training set; fine-tuned a Llama 3 model on the combined data.
      - name: Directed Reading Program (three terms)
        summary: Department of Mathematics, Rutgers University
        start_date: 2024-06
        end_date: 2026-05
        highlights:
          - Directed reading with graduate mentors Forrest Thurman and Dennis Hou on stochastic calculus, stationary time series, and RKHS; a symposium talk each term.

    Projects:
      - name: Hierarchical Bayesian Model of NFL Team Strength
        summary: Course project, Advanced Simulation Methods for Finance (graduate), solo
        start_date: 2025-11
        end_date: 2025-12
        highlights:
          - Modeled all 272 games of the 2024-25 NFL regular season with a hierarchical AR(1) model of weekly team ability; wrote a vectorized, team-blocked MCMC sampler.
          - "Compared static, independent weekly, and AR(1) models: home-field advantage about 2 points across all three; week-to-week persistence about 0.75."
          - Produced Wild Card win probabilities from 10,000 posterior-predictive simulations per game.
      - name: "Pharma Spatial: Promotion, Prescribing, and Disease Burden"
        summary: Personal project (github.com/Shadowknight9284/pharma-spatial)
        start_date: 2026-11
        end_date: present
        highlights:
          - Built a PostGIS pipeline linking about 18 GB of records a year to the prescriber and county level, and an interactive D3 county map.
          - Fit an additive Gaussian process with local and regional Matérn kernels, checked by cross-validation against a linear baseline.
      - name: "QuoteGate: Fail-Safe Simulated Trading System"
        summary: "HackRU Fall 2026: prize winner, Lucera Trading Systems Challenge track"
        start_date: 2026-10
        end_date: 2026-10
        highlights:
          - Simulated quote aggregation and order routing that refuses stale prices, halts on unknown order outcomes, and reconciles every fill; 224 automated tests.
          - Showed an order-book-imbalance signal is real (hit rate 0.633 vs. 0.502 under a null) but unprofitable after spread and fees across 30 seeded runs.
      - name: Probabilistic Stock-Price Forecasting Pipeline
        summary: Course final project, CS 439 Introduction to Data Science
        start_date: 2025-11
        end_date: 2025-12
        highlights:
          - "Four-stage pipeline: volatility and mean-reversion estimation, fractional Brownian motion path simulation, XGBoost trained on synthetic plus real data, and Monte Carlo with kernel density estimates for forecast intervals."
      - name: Poker TrueSkill & Predictive Game Modeling
        summary: Personal project, in development
        start_date: 2026-09
        end_date: present
        highlights:
          - Bayesian TrueSkill rating system for multiplayer card games, tested on synthetic data; being adapted to rank entrants in the Rutgers Poker Club's poker-bot competition.
      - name: Private LLM & RAG Infrastructure
        summary: Personal homelab project
        start_date: 2025-06
        end_date: present
        highlights:
          - Built a 5-GPU Proxmox inference server (76 GB VRAM) running vLLM and LangGraph agents for local retrieval.
          - Runs my own agent orchestrator, a personal assistant that automates job tracking, applications, and daily planning, with a local voice-LLM interface.

    Experience:
      - company: Sanofi
        position: Advanced Analytics Intern
        location: Morristown, NJ
        start_date: 2026-05
        end_date: 2026-08
        highlights:
          - Built a Bayesian marketing mix model for a rare-disease product to estimate return on each marketing channel and guide reallocation of spend.
          - Built a Gaussian process tool that flags ZIP codes over- or under-represented relative to their neighbors across indications in IQVIA syndicated data.
          - Built Python/SQL pipelines from Snowflake to the marketing mix models and parallelized the team's model code.
          - "Side project: an LLM agent, used within the team, that converts natural-language requests into SQL."
      - company: Muni Health
        position: AI Researcher & Data Architect
        location: Remote
        start_date: 2024-07
        end_date: 2025-01
        highlights:
          - "Pre-seed startup: built the data aggregation and cleaning layer from the ground up, connecting public health record sources."
          - Built a prototype Llama 3 anomaly-detection agent for public health records.
          - Trained and led four interns on the company's data, internal systems, normalization, and validation.

    Presentations:
      - name: Synthetic offshore wind profiles with diffusion models
        summary: ROPES Lab group meeting (Prof. Mieth)
        date: 2026-08
      - name: Reproducing Kernel Hilbert Spaces & Nonparametric Function Estimation
        summary: Rutgers DRP Symposium
        date: 2026-05
      - name: Multi-Label Classification of Aviation Safety Reports
        summary: NSF REU End-of-Program Symposium, WPI
        date: 2025-08
      - name: Wold Decomposition Theorem
        summary: Rutgers DRP Symposium
        date: 2025-05
      - name: Introduction to Stochastic Calculus and Its Applications in Finance
        summary: Rutgers DRP Symposium
        date: 2024-08

    Teaching:
      - name: FIGS Peer Instructor (Instructor of Record), Exploring Data Science & Analytics
        summary: Rutgers University
        start_date: 2026-09
        end_date: 2026-12
        highlights:
          - Selected competitively; designed and teach a full 10-week seminar (syllabus, slides, assignments, rubrics) for 14 first-year students, and advise them one-on-one.
          - Completed 3 credits of pedagogy and curriculum-design training (Spring 2026).
      - name: Computer Science Tutor, RU CATS
        summary: Rutgers University
        start_date: 2025-09
        end_date: 2026-05
        highlights:
          - Tutored CS 111 (Introduction to Computer Science) and CS 112 (Data Structures), about 5 hours a week.
      - name: Honors College Peer Mentor
        summary: Rutgers University Honors College
        start_date: 2024-09
        end_date: 2025-05
        highlights:
          - Mentored and tutored about 5 students, around 6 hours a week, through sophomore year.

    Leadership:
      - name: Rutgers Data Science Club, President (Sep 2026 - present); Events Head (Sep 2024 - May 2026)
        start_date: 2024-09
        end_date: present
        highlights:
          - Grew the board from 7 to 17 members and membership from about 200 to 250; about 40 per meeting, 13 events per year.
          - Created and led 20+ workshops on statistics, machine learning, and data science.
          - Started the club's datathon (Fall 2025) and "Data Detectives" (judging which claims a dataset can support).
          - Built industry partnerships with companies including Bloomberg, LPL Financial, and Rockstar Games.
      - name: Rutgers Quantitative Finance Club, Senior Director, Road to Quantitative Finance
        start_date: 2025-03
        end_date: present
        highlights:
          - Lead the freshman mentorship program (about 15 new students a year; 40 enrolled); logistics organizer for an intercollegiate algorithmic trading competition (20+ schools).
      - name: RUDegrees.com, Co-creator (with Yash Nishikant)
        start_date: 2024-08
        end_date: present
        highlights:
          - Built a degree-planning website used by 550+ Rutgers students, parsing degree requirements into a database.
      - name: Rutgers Poker Club, President
        start_date: 2026-09
        end_date: present
        highlights:
          - Organize club tournaments and a poker-bot coding competition (Nov-Dec 2026); teach game theory, expected value, and decision-making under uncertainty.

    Skills:
      - name: Programming
        keywords: "Python, R, C++, SQL, C, MATLAB, Java, Git, Docker, Snowflake"
      - name: Methods
        keywords: "Bayesian inference, Gaussian processes, spatial & time-series methods, PyMC, PyTorch"
""")

# ---------- Lab page: match the CV's description of the hardware ----------
lab = (R / "_pages/lab.md").read_text()
lab = lab.replace("I run a small lab at home on a few machines in a Proxmox cluster.",
                  "I run a small lab at home: a Proxmox cluster with five GPUs.")
(R / "_pages/lab.md").write_text(lab)
for src, dst in (("out/prof_pic.jpg", "assets/img/prof_pic.jpg"), ("out/prof_pic.jpg", "headshot.jpg")):
    shutil.copy(W / src, R / dst)  # headshot from Math-Notes/DRP/headshot.pdf; headshot.jpg is what the resume's about_me.tex uses
print("updated from CV")
