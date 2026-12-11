import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="Daily Productivity Planner", page_icon="📅")

st.title("📅 AI Daily Productivity Planner")
st.write("Plan your day and achieve your goals!")

# User inputs
wake_time = st.time_input(
    "What time do you wake up?",
    value=datetime.strptime("07:00", "%H:%M").time()
)

work_hours = st.slider(
    "Work or study hours",
    min_value=1,
    max_value=16,
    value=8
)

goals = st.text_area(
    "Your goals for today",
    placeholder="Example: Complete assignment, study Python, exercise"
)

if st.button("Create My Daily Plan"):

    if not goals.strip():
        st.warning("Please enter your goals first.")

    else:
        # Convert goals into a list
        goal_list = [
            goal.strip()
            for goal in goals.replace(",", "\n").splitlines()
            if goal.strip()
        ]

        # Schedule starts from wake-up time
        current = datetime.combine(
            datetime.today(),
            wake_time
        )

        st.subheader("🌟 Your Daily Schedule")

        def show_task(start, duration, task):
            end = start + timedelta(minutes=duration)
            st.write(
                f"**{start.strftime('%I:%M %p')} - "
                f"{end.strftime('%I:%M %p')}**: {task}"
            )
            return end

        current = show_task(current, 30, "Wake up, freshen up and drink water")
        current = show_task(current, 30, "Breakfast and prepare for the day")

        # Split work into manageable blocks
        total_minutes = work_hours * 60
        number_of_goals = len(goal_list)
        block_minutes = max(25, total_minutes // number_of_goals)

        completed_minutes = 0

        for i, goal in enumerate(goal_list):
            remaining = total_minutes - completed_minutes

            if remaining <= 0:
                break

            duration = min(block_minutes, remaining)

            current = show_task(current, duration, goal)
            completed_minutes += duration

            if completed_minutes < total_minutes:
                current = show_task(current, 10, "Short break")

        current = show_task(current, 45, "Lunch and rest")
        current = show_task(current, 20, "Walk or light exercise")
        current = show_task(current, 30, "Review your progress")
        current = show_task(current, 30, "Dinner and relax")

        st.subheader("🎯 Today's Priorities")

        for i, goal in enumerate(goal_list[:3], start=1):
            st.write(f"{i}. {goal}")

        st.subheader("💡 Productivity Tips")
        st.write("- Focus on one task at a time.")
        st.write("- Keep your phone away while studying.")
        st.write("- Take short breaks between work sessions.")
        st.write("- Drink water and get enough rest.")
        st.write("- Review your progress before sleeping.")

        st.success("Your daily plan is ready. Have a productive day!")
