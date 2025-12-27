🏏 IPL Match Winner Predictor

🔗 Live App: (https://ipl-match-predictor-jjaeoxbr6gnbeq8ixrjpfe.streamlit.app/)
📂 GitHub Repo: (https://github.com/VivekVarma18/ipl-match-predictor)

📌 Project Overview:

The IPL Match Winner Predictor is an end-to-end machine learning web application that predicts the probable winner of an IPL match after the toss, using historical IPL data (2008–2025).

The app is inspired by real cricket platforms like Cricbuzz and ESPN, combining:

Cricket analytics

Machine learning

Interactive web UI

It provides match context, historical insights, venue trends, and a win probability prediction in a clean, user-friendly interface.

🎯 Key Features
📝 Match Setup:

Select Team 1 & Team 2

Select Venue

Choose Toss Winner & Decision

📋 Match Overview:

IPL season

Venue & city

Toss outcome

🤝 Head-to-Head Analysis:

Total matches played between teams

Wins for each team

🏟️ Venue Insights:

Matches played at venue

Batting-first win percentage

Chasing win percentage

🔮 Match Prediction:

Predicts winning team

Displays win probability

Shows winning team logo

🧠 Machine Learning Details:

Model: Logistic Regression

Features Used:

Team historical strength

Home/venue advantage

Toss winner

Toss decision (bat/field)

Target Variable: Match winner

The model is trained using cleaned IPL match data and saved using joblib for deployment.

📊 Dataset Information:

Source: Kaggle

Coverage: IPL seasons 2008–2025

Files Used:

matches_clean.csv – Match-level data

team_strength.json – Precomputed team strength scores

🛠️ Tech Stack:

Programming Language: Python

Data Processing: Pandas, NumPy

Machine Learning: Scikit-learn

Web Framework: Streamlit

Model Persistence: Joblib

Deployment: Streamlit Cloud

🚀 Live Deployment

The application is deployed using Streamlit Cloud and can be accessed via a public URL.

👉 (https://ipl-match-predictor-jjaeoxbr6gnbeq8ixrjpfe.streamlit.app/)

▶️ Run Locally

Follow these steps to run the app on your machine:

1️⃣ Clone the repository
git clone https://github.com/your-username/ipl-match-predictor.git
cd ipl-match-predictor

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the app
streamlit run app.py

📁 Project Structure
ipl-match-predictor/
│
├── app.py
├── requirements.txt
├── matches_clean.csv
├── team_strength.json
├── ipl_win_predictor.pkl
└── logos/
    ├── Chennai Super Kings.png
    ├── Mumbai Indians.png
    ├── Royal Challengers Bengaluru.png
    └── ...

🔮 Future Enhancements:

Player-level performance features

Playing XI & Impact Player rule

Recent form analysis

Advanced ML models (XGBoost, Random Forest)

Live match probability updates


📬 Contact

👤 Your Name: Rudraraju Vivek Varma
🔗 LinkedIn: (https://www.linkedin.com/in/vivek-varma-rudraraju-a01254291)
