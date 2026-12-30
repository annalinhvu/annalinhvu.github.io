# annalinhvu.github.io

**[View Portfolio ↗](https://annalinhvu.github.io/)**

Hi, I'm Anna (Linh), a data engineer based in New York City, originally from Vietnam. I build data infrastructure and analytics systems for enterprise clients, and outside of work, I enjoy creating small tools and databases inspired by my interests in cinema, photography, food, travel, and NYC.

This portfolio brings together my professional work, academic projects, and personal experiments. It's built with HTML, CSS, and JavaScript, with no frameworks or complicated setup.

---

## What's inside

The portfolio is organized into these sections:

- **work**: Professional data engineering work, including ETL pipelines, Snowflake warehouses, dashboards, API integrations, and academic projects from Penn Engineering. Click any tech tag to filter.
- **experience**: My professional background and experience.
- **personal project**: Personal projects exploring film, photography, travel, food, and community resources.
- **architecture**: A data platform diagram (sources, ingest, a bronze/silver/gold medallion on Snowflake, BigQuery, or Databricks, visualize, analyze, and data transfer along the way), plus an interactive, illustrative model of a marketing warehouse. Click any table to trace its lineage, columns, tests, and SQL.
- **terminal**: A small SQL engine (plus Python, Java, and C easter eggs) for querying the portfolio itself.

---

## Repo layout

```
index.html        the portfolio (single file: HTML, CSS, JS)
404.html          not-found page
assets/
  img/            profile photo, link-preview image
  data/           JSON the portfolio loads on demand
projects/         one folder per side project, each a standalone static page
robots.txt        crawler rules
sitemap.xml       page list for search engines
```

GitHub Pages serves the repo root as-is, so `index.html`, `404.html`, `robots.txt` and `sitemap.xml` stay at the top level.

---

## Personal Projects

### Doc & Experimental Film Tracker

A searchable tracker for documentary and experimental film festivals plus filmmaker and artist grants, from New York opportunities to international funds. Track submission deadlines, fees, funding, and eligibility in one place, and filter grants by focus, region, stage, and community.

**Stack:** HTML · JSON · JavaScript

### Analog Film Stock Database

A database for comparing analog film stocks, prices, and availability across vendors, along with a directory of film development labs. Search by film format, processing type (C-41, E-6, B&W, ECN-2), and other specifications.

**Stack:** HTML · JSON · JavaScript

### NYC Film Scene Map

An interactive map of New York City's independent film community, including cinemas, screening spaces, workshops, darkrooms, film labs, galleries, and community organizations. Browse locations by category and borough.

**Stack:** HTML · JSON · Leaflet.js

### Auteurs

[View Project ↗](https://annalinhvu.github.io/projects/filmmakers/)

A personal filmography archive featuring directors and performers whose work I admire. Includes biographies, curated filmographies, synopses, and photography, with options to explore by era, nationality, and style. The [Zhang Yimou profile](https://annalinhvu.github.io/projects/filmmakers/#director-90) includes 11 films and a guide to starting with *Raise the Red Lantern*.

**Stack:** HTML · JSON · JavaScript

### NYC Food Help Map

[View Project ↗](https://annalinhvu.github.io/projects/nyc-food-help/)

A public directory of free food assistance resources across NYC's five boroughs, including food pantries, soup kitchens, community meals, mobile programs, and home delivery services. Built to make existing community resources easier to find and navigate.

**Stack:** HTML · JSON · Leaflet.js

### NYC Adventure Log

[View Project ↗](https://annalinhvu.github.io/projects/nyc-adventure/)

A collection of things to see and do around New York City, from independent cinemas and exhibitions to restaurants, classes, and weekend trips. Organized by category and season, with a random activity picker for discovering something new.

**Stack:** HTML · JavaScript

### Only Good Things

A collection of small activities and self-care ideas inspired by a daily calendar. Browse suggestions by season, mood, duration, and setting, with daily recommendations and local progress tracking.

**Stack:** HTML · JSON · JavaScript

### Cơm Nhà

A Vietnamese recipe collection organized by region: Miền Bắc, Miền Trung, and Miền Nam. Search recipes by ingredient or category, save favorites, and explore regional dishes. Originally created as a way to organize recipes from home.

**Stack:** HTML · JSON · JavaScript

### Departure Lounge

A travel wish list and planning tool inspired by airline boarding passes. Explore destinations, save places and experiences, estimate travel budgets, and organize future trips with an interactive calendar and destination tracker.

**Stack:** HTML · JSON · D3.js

### Global Donation Guide

[View Project ↗](https://annalinhvu.github.io/projects/global-donation-guide/)

An independently researched directory of nonprofit organizations working in crisis relief, hunger and poverty, children's health, and animal welfare. Each entry includes information about the organization and a direct donation link, without rankings or affiliate partnerships.

**Stack:** HTML · JavaScript

---

## Tech

The portfolio is built primarily with vanilla HTML, CSS, and JavaScript, using JSON for structured data, Leaflet.js for interactive maps, and D3.js for visualizations. Everything is hosted on GitHub Pages.

My professional work involves Python, SQL, Snowflake, BigQuery, Matillion, AWS, REST APIs, Tableau, and Looker, with a focus on data engineering, analytics, and automation.

---

## Running locally

Clone the repository and start a local server:

```bash
git clone https://github.com/annalinhvu/annalinhvu.github.io.git
cd annalinhvu.github.io
python3 -m http.server 8080
```

Then open [http://localhost:8080](http://localhost:8080).
