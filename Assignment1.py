
import streamlit as st

st.set_page_config(page_title="Fitness Coach", page_icon="💪")
st.title("💪 AI Personal Fitness Coach")
st.write("Create your personal weekly fitness plan!")

age = st.number_input("Age", 15, 100, 22)
weight = st.number_input("Weight (kg)", 20.0, 250.0, 60.0)
goal = st.selectbox(
    "Fitness Goal",
    ["Weight Loss", "Muscle Gain", "Stay Fit", "Improve Stamina"]
)
minutes = st.slider("Daily workout time (minutes)", 10, 120, 30)

if st.button("Generate Fitness Plan"):
    st.subheader("Your 7-Day Fitness Plan")

    workouts = [
        "Full-body beginner workout",
        "Brisk walking",
        "Light strength exercises",
        "Walking and stretching",
        "Full-body beginner workout",
        "Fun activity or gentle cycling",
        "Rest and recovery"
    ]

    for day, workout in enumerate(workouts, 1):
        st.write(f"**Day {day}:** {workout} — up to {minutes} minutes")

    st.subheader("Healthy Diet Tips")
    st.write("- Eat balanced meals with vegetables and protein.")
    st.write("- Drink enough water throughout the day.")
    st.write("- Include fruits and whole grains.")
    st.write("- Get adequate sleep and recovery.")

    st.subheader("Your Goal")
    st.write(f"Goal: {goal}")
    st.write(f"Age: {age} | Weight: {weight} kg")

    st.success("Your starter fitness plan is ready!")

    st.caption(
        "General demo only. Exercise needs vary by person. "
        "Seek professional advice if you have health concerns."
    )
