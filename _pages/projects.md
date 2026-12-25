---
layout: page
title: projects
permalink: /projects/
description: Research and things I've built. Each card links to details or code.
nav: true
nav_order: 4
display_categories: [research, built]
horizontal: false
_styles: >
  .projects .card-title { font-size: 1.25rem; line-height: 1.3; }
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
