import streamlit as st
import pandas as pd
import numpy as np
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import base64

st.set_page_config(page_title="Gutsense - Digestive Health AI", layout="centered")
st.markdown("""
    <style>
    .main { background-color: #f0f4f8; font-family: 'Segoe UI', sans-serif; max-width: 700px; margin: auto;}
    .block-container { padding: 2rem 2rem; }
    .stButton>button {
        background-color: #2b6777;
        color: white;
        padding: 0.6em 1.2em;
        border-radius: 10px;
        border: none;
        font-size: 1rem;
        transition: background-color 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #1b4551;
    }
    .stTitle, .stMarkdown h4 {
        color: #2b6777;
        text-align: center;
    }
    .stSelectbox label, .stSlider label {
        font-weight: 600;
    }
    .stDataFrameContainer { border: 1px solid #ccc; border-radius: 8px; padding: 0.5rem; }
    </style>
""", unsafe_allow_html=True)

# Synthetic Dataset Generator
def generate_dataset(n=2500):
    np.random.seed(42)
    foods = ['spicy', 'oily', 'dairy', 'sweet', 'fibrous', 'bland', 'fermented', 'fried', 'gluten-rich', 'processed', 'raw','junk food' ,'fast food', 'caffeinated', 'grilled']
    times = ['morning', 'afternoon', 'evening', 'night']
    portion_sizes = ['small', 'medium', 'large']
    activities = ['low', 'medium', 'high']
    symptoms = ['bloating', 'acid reflux', 'constipation', 'diarrhea', 'nausea', 'stomach cramps', 'none']

    data = {
        'food': np.random.choice(foods, n),
        'time': np.random.choice(times, n),
        'portion': np.random.choice(portion_sizes, n),
        'water': np.round(np.random.uniform(0.5, 3.5, n), 1),
        'sleep': np.random.randint(3, 10, n),
        'activity': np.random.choice(activities, n),
        'symptom': np.random.choice(symptoms, n, p=[0.2, 0.18, 0.15, 0.12, 0.12, 0.13, 0.1])
    }
    return pd.DataFrame(data)

# Preprocessing & Model Training
def preprocess_and_train(df):
    le_food = LabelEncoder()
    le_time = LabelEncoder()
    le_portion = LabelEncoder()
    le_activity = LabelEncoder()
    le_symptom = LabelEncoder()

    df['food_enc'] = le_food.fit_transform(df['food'])
    df['time_enc'] = le_time.fit_transform(df['time'])
    df['portion_enc'] = le_portion.fit_transform(df['portion'])
    df['activity_enc'] = le_activity.fit_transform(df['activity'])
    df['symptom_enc'] = le_symptom.fit_transform(df['symptom'])

    X = df[['food_enc', 'time_enc', 'portion_enc', 'water', 'sleep', 'activity_enc']]
    y = df['symptom_enc']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    return model, le_food, le_time, le_portion, le_activity, le_symptom

# Predict Function
def predict(model, le_food, le_time, le_portion, le_activity, le_symptom, user_input):
    user_df = pd.DataFrame([user_input])
    user_df['food_enc'] = le_food.transform(user_df['food'])
    user_df['time_enc'] = le_time.transform(user_df['time'])
    user_df['portion_enc'] = le_portion.transform(user_df['portion'])
    user_df['activity_enc'] = le_activity.transform(user_df['activity'])

    features = user_df[['food_enc', 'time_enc', 'portion_enc', 'water', 'sleep', 'activity_enc']]
    prediction = model.predict(features)[0]
    return le_symptom.inverse_transform([prediction])[0]

# Gut Score Calculator
def calculate_gut_score(water, sleep, activity):
    score = float(water) * 10 + int(sleep) * 5
    score += {'low': 5, 'medium': 10, 'high': 15}.get(activity, 0)
    return min(int(score), 100)

# Save User History
def save_history(entry):
    file = "gut_history.csv"
    df = pd.DataFrame([entry])
    if os.path.exists(file):
        df.to_csv(file, mode='a', header=False, index=False)
    else:
        df.to_csv(file, index=False)

# Download Link
def download_csv(data):
    csv = data.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    st.markdown(f'<a href="data:file/csv;base64,{b64}" download="gut_report.csv">📥 Download Your Gut Report</a>', unsafe_allow_html=True)

# Main App
def main():
    st.title("🧠 Gutsense - AI for Your Digestive Health")
    st.markdown("""
    <h4 style='color:#444;'>Understand your gut. Predict issues. Improve lifestyle.</h4>
    """, unsafe_allow_html=True)

    df = generate_dataset()
    
    # Save dataset locally
    df.to_csv("generated_data.csv", index=False)

    # Download generated dataset
    if st.checkbox("📥 Download Generated Dataset"):
        st.dataframe(df.head())  # Optional preview
        download_csv(df)

    model, le_food, le_time, le_portion, le_activity, le_symptom = preprocess_and_train(df)

    st.subheader("📋 Enter Your Daily Info")
    food = st.selectbox("🍽️ What did you eat?", ['spicy', 'oily', 'dairy', 'sweet', 'fibrous', 'bland', 'fermented', 'fried', 'gluten-rich', 'processed', 'raw', 'fast food', 'caffeinated', 'grilled'])
    time = st.selectbox("⏰ Time of meal", ['morning', 'afternoon', 'evening', 'night'])
    portion = st.selectbox("🍛 Portion size", ['small', 'medium', 'large'])
    water = st.slider("💧 Water intake (liters)", 0.5, 5.0, 2.0, step=0.1)
    sleep = st.slider("😴 Sleep quality (1-10)", 1, 10, 7)
    activity = st.selectbox("🏃 Activity level", ['low', 'medium', 'high'])

    if st.button("🔍 Predict Digestive Issue"):
        user_input = {
            'food': food,
            'time': time,
            'portion': portion,
            'water': water,
            'sleep': sleep,
            'activity': activity
        }
        prediction = predict(model, le_food, le_time, le_portion, le_activity, le_symptom, user_input)
        gut_score = calculate_gut_score(water, sleep, activity)

        st.warning(f"🥴 Predicted Digestive Issue: {prediction}")
        st.success(f"💡 Gut Health Score: {gut_score}/100")

        tips = {
            "bloating": "Reduce portion size and eat more fibrous foods.",
            "acid reflux": "Avoid late-night spicy or oily meals.",
            "constipation": "Increase fiber intake and hydration.",
            "diarrhea": "Stick to light, cooked foods and hydrate well.",
            "nausea": "Avoid fried or heavy foods; try ginger or mint.",
            "stomach cramps": "Eat in smaller amounts and reduce acidic foods.",
            "none": "Great job! Keep maintaining your healthy habits."
        }
        st.info(f"🩺 Tip: {tips.get(prediction, 'Stay healthy!')}")

        user_input['prediction'] = prediction
        user_input['gut_score'] = gut_score
        save_history(user_input)

    if st.checkbox("📂 Show My Gut History"):
        if os.path.exists("gut_history.csv"):
            hist_df = pd.read_csv("gut_history.csv")
            st.dataframe(hist_df)
            if 'gut_score' in hist_df:
                st.subheader("📈 Gut Score Over Time")
                st.line_chart(hist_df['gut_score'])
            download_csv(hist_df)
        else:
            st.info("No history found yet. Start tracking your health!")

if __name__ == '__main__':
    main()