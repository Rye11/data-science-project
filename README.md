# Hit or Miss: Visualizing What Makes a Film a Success

A complete data-visualization workflow on the **TMDB 5000 Movie Dataset**:
what makes a film a hit — audience ratings and box-office profitability —
from film metadata alone, told through 11 story-telling figures and an
interactive Streamlit dashboard.

## 1. The problem / research question

The film industry commits tens of millions of dollars to a production
before any audience feedback exists. This project asks: **what does a
century of film metadata reveal about what makes a film a hit — and how
can that story be told honestly in charts?**

## 2. Dataset source and usage permissions

- **Source:** [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) (Kaggle), downloaded programmatically via `kagglehub`.
- **Contents:** 4,803 films (1916–2017) — budget, revenue, genres, keywords,
  cast/crew, runtime, popularity, ratings — plus a credits table.
- **Permissions:** public research dataset distributed by Kaggle for
  learning and research; used here for academic coursework. No personal
  data is included, and no restricted or licensed data is used.

## 3. Methods and tools

- **Workflow:** Ken Jee's seven-stage data-science pipeline, with model
  building descoped in the final revision — six stages executed: planning,
  collection, cleaning, exploratory analysis, production, documentation.
- **Tools:** Python — pandas, NumPy, matplotlib, seaborn, Streamlit, Jupyter.
- **Design system:** a validated colourblind-safe palette, one measure per
  axis, declared log scales, labelled reference lines, titles that state
  the finding. The key visuals are audited against Alberto Cairo's five
  questions (truthful / functional / beautiful / insightful + guidelines).

## 4. Key findings and one limitation

**Key findings (five, one figure each):**

1. Ratings concentrate around 6; only **20.6%** of films reach the 7.0 hit
   line — hits are rare by construction.
2. **Money does not buy success:** loss-making films sit below the
   break-even line at *every* budget level.
3. **Audience pull beats money:** popularity (r = 0.27) and vote count
   (r = 0.31) correlate with rating far more strongly than budget (r = 0.09).
4. **Animation** turns modest budgets into the best median return on
   investment (+1.3).
5. **Hits are getting rarer:** the 7.0+ share drifted down from ~0.4 (1980s)
   to ~0.15 (2010s), while decade means stayed near 6 (6.9 → 5.9).

**One limitation:** the dataset ends in 2017, before the streaming era.
Popularity and vote count also accrue partly *after* release, so the
correlations are best read as trajectory patterns at or shortly after
release — not pure pre-release forecasts.

## 5. Instructions for running the analysis

```bash
# 1. Install the dependencies (Python 3.11+)
pip install -r requirements.txt

# 2. Reproduce the full analysis
jupyter notebook Notebook/
#    open hit_or_miss_full_analysis.ipynb — already executed (44 cells,
#    11 figures, 0 errors); run all cells to re-execute end-to-end.
#    (Reads data/raw and data/processed, which are bundled in this repo.)

# 3. Run the dashboard
streamlit run dashboard/app.py
#    Explore tab: live decade/genre filters + headline charts.
#    Story tab: the five findings with the story-telling figures.
```

Everything above is reproducible from this repository alone — no external
downloads, keys, or credentials required.

## Repository layout

```
├── README.md                # this file
├── requirements.txt         # Python dependencies
├── Notebook/hit_or_miss_full_analysis.ipynb   # the complete executed notebook
├── figures/                 # the 11 story-telling figures (fig01-11.png)
├── dashboard/app.py         # Streamlit app (Explore + Story)
└── data/
    ├── raw/                 # tmdb_5000_movies.csv, tmdb_5000_credits.csv
    └── processed/           # movies_clean.csv + cleaning_log.txt
```
