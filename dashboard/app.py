"""CISC3015 individual project - movie analytics dashboard (S6 production).

Run from the project root:
    streamlit run dashboard/app.py

Tabs: Explore (live filters + headline charts), Story (the visual findings
of the analysis, presented with the story-telling figures).
"""
import ast
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "processed", "movies_clean.csv")
FIG = os.path.join(ROOT, "figures")

# design tokens (same validated system as eda.py)
BLUE = "#2a78d6"
ORANGE = "#eb6834"
RED = "#e34948"
MUTED = "#898781"
INK = "#0b0b0b"
INK2 = "#52514e"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
SURFACE = "#fcfcfb"

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.edgecolor": AXIS, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.grid": True, "axes.axisbelow": True,
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.titlesize": 12.5, "axes.titleweight": "bold",
})


@st.cache_data
def load_data():
    df = pd.read_csv(DATA)
    df["genres_list"] = df["genres_list"].apply(ast.literal_eval)
    return df


df = load_data()
GENRES = sorted({g for gl in df["genres_list"] for g in gl})

st.set_page_config(page_title="Movie Analytics - CISC3015", layout="wide")
st.sidebar.title("Movie Analytics")
st.sidebar.caption("CISC3015 individual project · HUANG JIABAO (UC316512)")
st.sidebar.markdown(
    "TMDB 5000 film dataset (1916-2017).  **Explore** re-draws the headline "
    "charts under live filters; **Story** walks through the five visual "
    "findings with the story-telling figures.")

tab_explore, tab_story = st.tabs(["Explore", "Story"])

# --------------------------------------------------------------- explore ----
with tab_explore:
    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Films", f"{len(df):,}")
    d2.metric("Mean rating", f"{df['vote_average'].mean():.2f}")
    d3.metric("Rated 7.0+", f"{(df['vote_average'] >= 7.0).mean():.0%}")
    d4.metric("Profitable*",
              f"{(df.loc[df['budget'] > 0, 'revenue'] > df.loc[df['budget'] > 0, 'budget']).mean():.0%}",
              help="* among films with a reported budget")

    c1, c2 = st.columns([1, 2])
    with c1:
        decades = sorted(df["decade"].unique())
        sel = st.select_slider("Decade", options=decades,
                               value=(decades[0], decades[-1]))
    with c2:
        genre_pick = st.multiselect("Genres", GENRES, default=[])

    sub = df[(df["decade"] >= sel[0]) & (df["decade"] <= sel[1])]
    if genre_pick:
        sub = sub[sub["genres_list"].apply(lambda g: any(x in g for x in genre_pick))]
    st.caption(f"{len(sub):,} films match the filters")

    ch1, ch2 = st.columns(2)
    with ch1:
        fig, ax = plt.subplots(figsize=(6.4, 3.8))
        ax.hist(sub["vote_average"], bins=30, color=BLUE, edgecolor=SURFACE)
        ax.axvline(sub["vote_average"].mean(), color=INK2, linestyle="--", linewidth=2)
        ax.set_title(f"Rating distribution ({len(sub):,} films)")
        ax.set_xlabel("Audience rating (0-10)")
        ax.set_ylabel("Number of films")
        st.pyplot(fig)
    with ch2:
        fig, ax = plt.subplots(figsize=(6.4, 3.8))
        m = sub[sub["budget"] > 0]
        ax.scatter(m["budget"] / 1e6, m["revenue"] / 1e6, s=7, alpha=0.4,
                   color=BLUE, linewidths=0)
        lim = (0.05, 400)
        ax.plot(lim, lim, color=INK2, linestyle="--", linewidth=1.5)
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(lim); ax.set_ylim(lim)
        ax.set_title("Budget vs revenue (USD millions, log scale)")
        ax.set_xlabel("Budget")
        ax.set_ylabel("Revenue")
        st.pyplot(fig)

    st.subheader("Top-grossing films (filtered)")
    st.dataframe(
        sub.nlargest(10, "revenue")[["title", "release_year", "budget", "revenue"]]
        .assign(budget_m=lambda x: (x["budget"] / 1e6).round(1),
                revenue_m=lambda x: (x["revenue"] / 1e6).round(1))
        [["title", "release_year", "budget_m", "revenue_m"]]
        .rename(columns={"budget_m": "budget $M", "revenue_m": "revenue $M"}),
        hide_index=True, width="stretch")

# --------------------------------------------------------------- story ------
STORY = [
    ("fig01_rating_distribution.png",
     "**1. Hits are rare by construction.** Ratings concentrate around 6; "
     "only **20.6%** of films ever reach the 7.0 hit line."),
    ("fig03_budget_vs_revenue.png",
     "**2. Money does not buy success.** Loss-making films (red) sit below "
     "the break-even line at *every* budget level."),
    ("fig04_correlation_heatmap.png",
     "**3. Audience pull beats money.** Popularity (r = 0.27) and vote count "
     "(r = 0.31) correlate with rating far more strongly than budget "
     "(r = 0.09)."),
    ("fig09_roi_by_genre.png",
     "**4. Animation turns small budgets into the best returns**, with a "
     "median return on investment of +1.3."),
    ("fig11_hit_share_heatmap.png",
     "**5. Hits are getting rarer.** The share of 7.0+ films drifts down "
     "from ~0.4 (1980s) to ~0.15 (2010s); season barely moves it."),
]

with tab_story:
    st.subheader("The visual story — five findings, five figures")
    st.markdown(
        "Each finding below is a chart drawn with the project's validated "
        "colourblind-safe palette and titled with its conclusion, following "
        "Alberto Cairo's guidelines (truthful / functional / beautiful / "
        "insightful). Full design critique in the notebook.")
    for i in range(0, len(STORY), 2):
        pair = STORY[i:i + 2]
        cols = st.columns(2)
        for col, (fname, caption) in zip(cols, pair):
            path = os.path.join(FIG, fname)
            with col:
                if os.path.exists(path):
                    st.image(path, width=470)
                st.markdown(caption)
