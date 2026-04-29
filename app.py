import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from datetime import datetime
import os

# ------------------ STYLE ------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #ffd1dc, #ffe6f0);
}

/* Card */
.card {
    background: rgba(255,255,255,0.9);
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}

/* FORCE BLACK TEXT */
html, body, [class*="css"], label, div, p, span {
    color: black !important;
}

/* Title */
.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(45deg, #ff69b4, #ff1493);
    color: white !important;
    border-radius: 25px;
    padding: 10px 20px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    transform: scale(1.05);
}

input {
    background-color: white !important;
    color: black !important;
}

</style>
""", unsafe_allow_html=True)

# ------------------ LOGIN ------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("Login")
name = st.text_input("Enter your name")

if name == "":
    st.warning("Enter your name to continue")
    st.stop()

st.success(f"Welcome, {name}!")

st.markdown("</div>", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.markdown("<div class='title'>Student Performance Predictor</div>", unsafe_allow_html=True)
st.write("Adjust your habits below")

# ------------------ MODEL ------------------
data = pd.read_csv("data.csv")

X = data[['StudyHours', 'SleepHours', 'PhoneUsage']]
y = data['Marks']

model = LinearRegression()
model.fit(X, y)

# ------------------ INPUT ------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

study = st.slider("Study Hours", 0, 12, 5)
sleep = st.slider("Sleep Hours", 0, 12, 7)
phone = st.slider("Phone Usage", 0, 10, 3)

st.markdown("</div>", unsafe_allow_html=True)

# ------------------ PREDICTION ------------------
input_data = pd.DataFrame([[study, sleep, phone]],
columns=['StudyHours','SleepHours','PhoneUsage'])

prediction = model.predict(input_data)
score = prediction[0]

# ------------------ RESULT CARD ------------------
if score >= 85:
    color = "#d4edda"
    border = "#28a745"
    text_color = "#155724"
    message = "Excellent Performance"
elif score >= 60:
    color = "#fff3cd"
    border = "#ffc107"
    text_color = "#856404"
    message = "Good, can improve more"
else:
    color = "#f8d7da"
    border = "#dc3545"
    text_color = "#721c24"
    message = "Needs Improvement"

st.markdown(f"""
<div style="
    background:{color};
    padding:25px;
    border-radius:15px;
    text-align:center;
    border:2px solid {border};
">
    <div style="font-size:30px; font-weight:bold; color:{text_color};">
        {score:.2f}
    </div>
    <div style="font-size:16px; color:{text_color}; margin-top:5px;">
        Predicted Marks
    </div>
    <div style="font-size:18px; font-weight:600; color:{text_color}; margin-top:10px;">
        {message}
    </div>
</div>
""", unsafe_allow_html=True)

# ------------------ BUTTONS ------------------
col1, col2 = st.columns(2)

with col1:
    if st.button("Save Result"):
        new_data = pd.DataFrame([{
            "Name": name,
            "StudyHours": study,
            "SleepHours": sleep,
            "PhoneUsage": phone,
            "Marks": score,
            "Time": datetime.now()
        }])

        file = "results.csv"

        if os.path.exists(file):
            old = pd.read_csv(file)
            updated = pd.concat([old, new_data], ignore_index=True)
            updated.to_csv(file, index=False)
        else:
            new_data.to_csv(file, index=False)

        st.success("Saved successfully")

with col2:
    show = st.button("Show Tips")

# ------------------ INSIGHTS ------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("Insights")

if phone > study:
    st.write("Phone usage is higher than study time")

if sleep < 6:
    st.write("Low sleep may affect performance")

if study >= 7:
    st.write("Strong study habits detected")

st.markdown("</div>", unsafe_allow_html=True)

# ------------------ TIPS ------------------
if show:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("Suggestions to Improve")

    if study < 5:
        st.write("Increase study time to 6–8 hours")

    if sleep < 6:
        st.write("Maintain proper sleep schedule")

    if phone > 4:
        st.write("Reduce phone usage")

    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ GRAPHS ------------------
col1, col2 = st.columns(2)

labels = ["Study", "Sleep", "Phone"]

with col1:
    st.subheader("Your Input")

    fig1, ax1 = plt.subplots()
    ax1.bar(labels, [study, sleep, phone])
    st.pyplot(fig1)

with col2:
    st.subheader("Ideal vs Yours")

    ideal = [8, 7, 2]

    fig2, ax2 = plt.subplots()
    x = range(len(labels))

    ax2.bar(x, [study, sleep, phone], width=0.4, label="You")
    ax2.bar([i + 0.4 for i in x], ideal, width=0.4, label="Ideal")

    ax2.set_xticks([i + 0.2 for i in x])
    ax2.set_xticklabels(labels)
    ax2.legend()

    st.pyplot(fig2)

# ------------------ FOOTER ------------------
st.markdown("---")
st.caption(f"Logged in as {name}")