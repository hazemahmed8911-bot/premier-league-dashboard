# ⚽ Premier League Dashboard

Interactive BI dashboard built with Streamlit and Plotly, analyzing 6,840 Premier League matches (2000 onward).

🔗 **Live App:** [hazem-premier-league.streamlit.app](https://hazem-premier-league.streamlit.app)

## Features
- 3 sidebar filters (season, home team, match result) with empty-state handling
- KPI cards with deltas vs. all matches
- Interactive Plotly charts: goals trend, top home teams, goals vs points relationship
- Automated insight callout
- Download filtered data as CSV

## Run Locally
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    streamlit run app.py

## Screenshots
![Overview](screenshots/overview.png)
![Charts](screenshots/charts.png)
![Relationship](screenshots/relationship.png)

## Business Recommendations

1. **Prioritize broadcast and sponsorship deals around the top home-scoring clubs.**
   Arsenal, Chelsea and Man United each scored roughly 730-755 goals at home,
   well ahead of the rest of the top 10. Matches at their grounds deliver the
   most attacking entertainment, so they are the strongest assets for
   broadcasters and sponsors.

2. **Treat home advantage as a key factor in ticketing and match scheduling.**
   Home goals and home points move almost in a straight line, which means clubs
   that score at home convert it directly into points. Price premium tickets and
   schedule marquee fixtures at high-scoring home grounds to maximize attendance
   and revenue.

3. **Market the league's high-scoring seasons and investigate the dips.**
   Average goals per match peaked near 2.8 (2011/2012 and 2016/2017) and bottomed
   near 2.45 (2006/2007). Highlight high-scoring eras in promotions, and study
   what drove the low-scoring seasons (tactics, rules, team mix) to keep the
   product attractive.
