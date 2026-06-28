import streamlit as st
import pickle
import pandas as pd

# Load model
pipe = pickle.load(open('ipl_win_predictor.pkl', 'rb'))

teams = [
    'Chennai Super Kings', 'Delhi Capitals', 'Gujarat Titans',
    'Kolkata Knight Riders', 'Lucknow Super Giants', 'Mumbai Indians',
    'Punjab Kings', 'Rajasthan Royals', 'Royal Challengers Bangalore',
    'Sunrisers Hyderabad'
]

cities = ['Ahmedabad', 'Bangalore', 'Chennai', 'Delhi', 'Dubai',
          'Hyderabad', 'Jaipur', 'Kolkata', 'Mumbai', 'Navi Mumbai',
          'Pune', 'Sharjah']

st.title('🏏 IPL Win Probability Predictor')

col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox('Batting Team', sorted(teams))
with col2:
    bowling_team = st.selectbox('Bowling Team', sorted(teams))

city = st.selectbox('City', sorted(cities))
target = st.number_input('Target', min_value=1, max_value=300, value=180)

col3, col4, col5 = st.columns(3)
with col3:
    score = st.number_input('Current Score', min_value=0, max_value=300, value=0)
with col4:
    overs = st.number_input('Overs Done', min_value=0.0, max_value=20.0, step=0.1, value=0.0)
with col5:
    wickets = st.number_input('Wickets Out', min_value=0, max_value=9, value=0)

if st.button('Predict'):
    if batting_team == bowling_team:
        st.error('Batting and bowling team cannot be the same!')
    else:
        balls_done = int(overs) * 6 + int(round((overs % 1) * 10))
        balls_left = 120 - balls_done
        runs_left = target - score
        wickets_left = 10 - wickets
        crr = (score * 6) / balls_done if balls_done > 0 else 0
        rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

        input_df = pd.DataFrame({
            'batting_team': [batting_team],
            'bowling_team': [bowling_team],
            'city': [city],
            'runs_left': [runs_left],
            'balls_left': [balls_left],
            'wickets_left': [wickets_left],
            'crr': [crr],
            'rrr': [rrr]
        })

        result = pipe.predict_proba(input_df)
        loss_prob = round(result[0][0] * 100)
        win_prob = round(result[0][1] * 100)

        st.markdown('---')
        col6, col7 = st.columns(2)
        with col6:
            st.metric(f'{batting_team}', f'{win_prob}%')
        with col7:
            st.metric(f'{bowling_team}', f'{loss_prob}%')
        
        st.progress(win_prob / 100)