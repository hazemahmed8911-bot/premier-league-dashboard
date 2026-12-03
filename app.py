import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Premier League Dashboard", page_icon="⚽", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("data/final_dataset.csv", encoding="latin-1")
    df = df.drop(columns=["Unnamed: 0"])
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
    df = df.dropna(subset=["Date"])
    df["Season"] = df["Date"].apply(
        lambda d: f"{d.year}/{d.year + 1}" if d.month >= 8 else f"{d.year - 1}/{d.year}"
    )
    df["TotalGoals"] = df["FTHG"] + df["FTAG"]
    # Rebuild the result from the goals so it is always H / D / A
    df["Result"] = df.apply(
        lambda r: "H" if r["FTHG"] > r["FTAG"] else ("A" if r["FTHG"] < r["FTAG"] else "D"),
        axis=1,
    )
    return df


df = load_data()

st.title("⚽ Premier League Dashboard")
st.caption("Premier League match results analysis: filter, explore, and download.")

# ---------------- Sidebar Filters ----------------
st.sidebar.header("Filters")

seasons = sorted(df["Season"].unique())
selected_seasons = st.sidebar.multiselect("Season", seasons, default=seasons)

teams = sorted(df["HomeTeam"].unique())
selected_teams = st.sidebar.multiselect("Home Team", teams, default=teams)

results = {"Home win": "H", "Draw": "D", "Away win": "A"}
selected_results = st.sidebar.multiselect(
    "Match result", list(results.keys()), default=list(results.keys())
)

fdf = df[
    df["Season"].isin(selected_seasons)
    & df["HomeTeam"].isin(selected_teams)
    & df["Result"].isin([results[r] for r in selected_results])
]

# Empty-state handling
if fdf.empty:
    st.warning("No matches match the selected filters. Please adjust them.")
    st.stop()

# ---------------- KPI Cards ----------------
matches = len(fdf)
avg_goals = fdf["TotalGoals"].mean()
home_win_pct = (fdf["Result"] == "H").mean() * 100
draw_pct = (fdf["Result"] == "D").mean() * 100

overall_avg_goals = df["TotalGoals"].mean()
overall_home_win = (df["Result"] == "H").mean() * 100
overall_draw = (df["Result"] == "D").mean() * 100

c1, c2, c3, c4 = st.columns(4)
c1.metric("Matches", f"{matches:,}")
c2.metric(
    "Avg Goals / Match",
    f"{avg_goals:.2f}",
    f"{avg_goals - overall_avg_goals:+.2f} vs all matches",
)
c3.metric(
    "Home Win %",
    f"{home_win_pct:.1f}%",
    f"{home_win_pct - overall_home_win:+.1f} pts vs all matches",
)
c4.metric(
    "Draw %",
    f"{draw_pct:.1f}%",
    f"{draw_pct - overall_draw:+.1f} pts vs all matches",
)

# ---------------- Automated Insight ----------------
home_stats = (
    fdf.groupby("HomeTeam")
    .agg(Games=("Result", "count"), Wins=("Result", lambda s: (s == "H").sum()))
    .query("Games >= 20")
)
if not home_stats.empty:
    home_stats["WinPct"] = home_stats["Wins"] / home_stats["Games"] * 100
    best = home_stats["WinPct"].idxmax()
    st.info(
        f"💡 **Insight:** {best} has the best home record in this selection, "
        f"winning {home_stats.loc[best, 'WinPct']:.1f}% of its home games."
    )
else:
    st.info("💡 Select more matches (20+ home games per team) to see an insight.")

# ---------------- Chart 1: Trend ----------------
st.subheader("Average Goals per Match by Season")
trend = fdf.groupby("Season")["TotalGoals"].mean().reset_index()
fig_trend = px.line(trend, x="Season", y="TotalGoals", markers=True)
fig_trend.update_layout(yaxis_title="Avg goals per match")
st.plotly_chart(fig_trend, use_container_width=True)

# ---------------- Chart 2: Comparison ----------------
st.subheader("Top 10 Home Teams by Goals Scored at Home")
top_home = (
    fdf.groupby("HomeTeam")["FTHG"].sum().sort_values(ascending=False).head(10).reset_index()
)
fig_bar = px.bar(top_home.sort_values("FTHG"), x="FTHG", y="HomeTeam", orientation="h")
fig_bar.update_layout(xaxis_title="Home goals", yaxis_title="Team")
st.plotly_chart(fig_bar, use_container_width=True)

# ---------------- Chart 3: Relationship ----------------
st.subheader("Relationship: Goals Scored vs Points (Home Teams)")
rel = (
    fdf.assign(Points=fdf["Result"].map({"H": 3, "D": 1, "A": 0}))
    .groupby("HomeTeam")
    .agg(GoalsScored=("FTHG", "sum"), HomePoints=("Points", "sum"))
    .reset_index()
)
fig_rel = px.scatter(
    rel, x="GoalsScored", y="HomePoints", hover_name="HomeTeam", trendline="ols"
)
fig_rel.update_layout(xaxis_title="Home goals scored", yaxis_title="Home points")
st.plotly_chart(fig_rel, use_container_width=True)

# ---------------- Download ----------------
st.download_button(
    "⬇️ Download filtered data (CSV)",
    data=fdf.to_csv(index=False).encode("utf-8"),
    file_name="filtered_premier_league.csv",
    mime="text/csv",
)