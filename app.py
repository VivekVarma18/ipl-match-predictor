import streamlit as st
import pandas as pd
import json
import joblib
import numpy as np
import os
import time

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="IPL Match Predictor",
    page_icon="🏆",
    layout="wide"
)

# ===============================
# STYLING
# ===============================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}
.header {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 14px;
    margin-bottom: 30px;
}
.trophy {
    font-size: 42px;
    animation: float 2s ease-in-out infinite;
}
@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
    100% { transform: translateY(0px); }
}
.section {
    background: linear-gradient(
        135deg,
        rgba(255,255,255,0.12),
        rgba(255,255,255,0.03)
    );
    padding: 20px;
    border-radius: 18px;
    margin-top: 22px;
    border: 1px solid rgba(255,255,255,0.18);
}
.section-title {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 14px;
}
.icon-badge {
    background: radial-gradient(circle, #ff512f, #f09819);
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 18px;
}
.vs {
    background: radial-gradient(circle, #ff416c, #ff4b2b);
    width: 55px;
    height: 55px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-weight: 900;
    font-size: 20px;
    animation: pulse 1.5s infinite;
}
@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.12); }
    100% { transform: scale(1); }
}
.stButton>button {
    background: linear-gradient(90deg,#ff512f,#f09819);
    color: white;
    border-radius: 32px;
    height: 3.6em;
    width: 100%;
    font-size: 20px;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

# ===============================
# HEADER
# ===============================
st.markdown("""
<div class="header">
    <div class="trophy">🏆</div>
    <h1>IPL MATCH PREDICTOR</h1>
</div>
""", unsafe_allow_html=True)

# ===============================
# LOAD DATA & MODEL
# ===============================
matches = pd.read_csv("matches_clean.csv")
with open("team_strength.json") as f:
    team_strength = json.load(f)
model = joblib.load("ipl_win_predictor.pkl")

TEAMS = [
    "Chennai Super Kings","Mumbai Indians","Royal Challengers Bengaluru",
    "Kolkata Knight Riders","Delhi Capitals","Rajasthan Royals",
    "Sunrisers Hyderabad","Punjab Kings","Gujarat Titans","Lucknow Super Giants"
]
VENUES = sorted(matches["venue"].dropna().unique())
LOGO_DIR = "logos"

# ===============================
# USER INPUTS
# ===============================
team1 = st.selectbox("Select Team 1", ["-- Select --"] + TEAMS)
team2 = st.selectbox("Select Team 2", ["-- Select --"] + TEAMS)
venue = st.selectbox("Venue", ["-- Select --"] + VENUES)

valid = (
    team1 != "-- Select --"
    and team2 != "-- Select --"
    and team1 != team2
    and venue != "-- Select --"
)

if valid:
    toss_winner = st.radio("Toss Winner", [team1, team2], horizontal=True)
    toss_decision = st.radio("Decision", ["bat", "field"], horizontal=True)
else:
    toss_winner = None
    toss_decision = None

# ===============================
# TEAM LOGOS + VS
# ===============================
if team1 != "-- Select --" and team2 != "-- Select --":
    c1, c2, c3 = st.columns([4,1,4])
    with c1:
        st.image(f"{LOGO_DIR}/{team1}.png", width=140)
        st.markdown(f"<b>{team1}</b>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='vs'>VS</div>", unsafe_allow_html=True)
    with c3:
        st.image(f"{LOGO_DIR}/{team2}.png", width=140)
        st.markdown(f"<b>{team2}</b>", unsafe_allow_html=True)

# ===============================
# MATCH OVERVIEW
# ===============================
if valid:
    st.markdown("<div class='section'>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-title">
        <div class="icon-badge">🏟️</div>
        Match Overview
    </div>
    """, unsafe_allow_html=True)

    season = matches[matches["venue"] == venue]["season"].max()
    city = matches[matches["venue"] == venue]["city"].dropna().unique()
    city = city[0] if len(city) > 0 else "N/A"

    st.write(f"**IPL Season:** {season}")
    st.write(f"**Venue:** {venue}, {city}")
    st.write(f"**Toss:** {toss_winner} chose to {toss_decision}")

    st.markdown("</div>", unsafe_allow_html=True)

# ===============================
# HEAD TO HEAD
# ===============================
if valid:
    h2h = matches[
        ((matches["team1"] == team1) & (matches["team2"] == team2)) |
        ((matches["team1"] == team2) & (matches["team2"] == team1))
    ]

    st.markdown("<div class='section'>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-title">
        <div class="icon-badge">⚔️</div>
        Head-to-Head Record
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Matches", h2h.shape[0])
    c2.metric(team1, (h2h["winner"] == team1).sum())
    c3.metric(team2, (h2h["winner"] == team2).sum())

    st.markdown("</div>", unsafe_allow_html=True)

# ===============================
# VENUE INSIGHTS
# ===============================
if valid:
    venue_matches = matches[matches["venue"] == venue]
    total_vm = venue_matches.shape[0]
    bat_first = (venue_matches["winner_runs"] > 0).sum()
    chase = (venue_matches["winner_wickets"] > 0).sum()

    st.markdown("<div class='section'>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-title">
        <div class="icon-badge">📊</div>
        Venue Insights
    </div>
    """, unsafe_allow_html=True)

    if total_vm > 0:
        st.write(f"Matches Played: {total_vm}")
        st.write(f"Batting First Win %: {bat_first/total_vm*100:.1f}%")
        st.write(f"Chasing Win %: {chase/total_vm*100:.1f}%")

    st.markdown("</div>", unsafe_allow_html=True)

# ===============================
# PREDICT WINNER BUTTON (FIXED)
# ===============================
if valid:
    st.markdown("<div class='section'>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-title">
        <div class="icon-badge">🔮</div>
        Match Prediction
    </div>
    """, unsafe_allow_html=True)

    predict = st.button("🔥 PREDICT WINNER")
    st.markdown("</div>", unsafe_allow_html=True)
else:
    predict = False

# ===============================
# PREDICTION RESULT
# ===============================
def home_flag(team, venue):
    return 1 if team.split()[0].lower() in venue.lower() else 0

if predict:
    with st.spinner("Analyzing match conditions..."):
        time.sleep(1.2)

        X = np.array([[
            team_strength.get(team1, 50),
            team_strength.get(team2, 50),
            home_flag(team1, venue),
            home_flag(team2, venue),
            1 if toss_winner == team1 else 0,
            1 if toss_winner == team2 else 0,
            1 if (toss_winner == team1 and toss_decision == "bat") else 0,
            1 if (toss_winner == team2 and toss_decision == "bat") else 0
        ]])

        probs = model.predict_proba(X)[0]
        pred = model.predict(X)[0]

        winner = team1 if pred == 1 else team2
        win_prob = probs[1] if pred == 1 else probs[0]

        st.markdown("<div class='section'>", unsafe_allow_html=True)
        st.image(f"{LOGO_DIR}/{winner}.png", width=160)
        st.markdown(f"## 🏆 {winner}")
        st.progress(int(win_prob * 100))
        st.markdown(f"### Win Probability: {win_prob*100:.1f}%")
        st.markdown("</div>", unsafe_allow_html=True)
