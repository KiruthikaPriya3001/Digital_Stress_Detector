import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Digital Stress Detector", layout="centered")

st.title("📱 Digital Stress Detector")
st.subheader("Analyze your digital usage and detect stress level")

screen_time = st.slider("Screen Time (hours/day)", 0, 15, 5)
app_switches = st.slider("App Switches (per day)", 0, 200, 50)
notifications = st.slider("Notifications (per day)", 0, 500, 100)
sleep_hours = st.slider("Sleep Hours", 0, 12, 7)

def calculate_stress_score(screen_time, app_switches, notifications, sleep_hours):
    score = (
        screen_time * 5 +
        app_switches * 0.3 +
        notifications * 0.2 -
        sleep_hours * 10
    )
    return max(0, min(100, score))

stress_score = calculate_stress_score(screen_time, app_switches, notifications, sleep_hours)

def classify_stress(score):
    if score < 30:
        return "Low"
    elif score < 70:
        return "Medium"
    else:
        return "High"

stress_level = classify_stress(stress_score)

def generate_insight(level):
    if level == "High":
        return "⚠️ High stress detected due to excessive screen time and low sleep."
    elif level == "Medium":
        return "⚡ Moderate stress. Try reducing notifications and screen exposure."
    else:
        return "✅ Healthy usage pattern. Keep maintaining balance."

insight = generate_insight(stress_level)

st.markdown("## 📊 Results")
st.metric("Stress Score", f"{stress_score:.2f}")
st.metric("Stress Level", stress_level)

st.info(insight)

st.markdown("## 📈 Live Usage Visualization")

data = pd.DataFrame({
    "Category": ["Screen Time", "App Switches", "Notifications", "Sleep"],
    "User Values": [screen_time, app_switches, notifications, sleep_hours],
    "Healthy Range": [6, 40, 50, 8]   # Ideal values
})

st.bar_chart(data.set_index("Category"))

st.markdown("## 🧩 Usage Distribution")

fig, ax = plt.subplots()
ax.pie(
    [screen_time, app_switches, notifications, sleep_hours],
    labels=["Screen", "Switches", "Notifications", "Sleep"],
    autopct='%1.1f%%'
)

st.pyplot(fig)

st.markdown("## 🎯 Stress Level Indicator")

st.progress(int(stress_score))

if stress_score < 30:
    st.success("🟢 Low Stress")
elif stress_score < 70:
    st.warning("🟡 Medium Stress")
else:
    st.error("🔴 High Stress")

st.markdown("## 💡 Recommendations")

if stress_level == "High":
    st.warning("Reduce screen time, disable notifications, and improve sleep.")
elif stress_level == "Medium":
    st.info("Try limiting app switching and schedule breaks.")
else:
    st.success("Great! Maintain your healthy routine.")