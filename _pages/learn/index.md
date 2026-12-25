---
layout: page
title: notes by Nav
permalink: /learn/
description: Short interactive lessons in probability, statistics and time series.
nav: false
---

{% assign lessons = site.pages | where_exp: "p", "p.lesson" | sort: "lesson" %}
{% for l in lessons %}
{{ l.lesson }}. [{{ l.title }}]({{ l.url | relative_url }}) ({{ l.topic }}, about {{ l.minutes }} minutes)<br>{{ l.description }}
{% endfor %}
