
import streamlit as st

st.set_page_config(page_title="AI Travel Planner", page_icon="✈️")

st.title("✈️ AI Travel Planner")
st.write("Plan your dream trip within your budget!")

city = st.text_input("Destination city", "Madurai")

budget = st.number_input(
    "Total budget (₹)",
    min_value=500,
    max_value=1000000,
    value=5000,
    step=500
)

interests = st.multiselect(
    "Your interests",
    ["Historical Places", "Nature", "Food", "Shopping", "Temples", "Adventure"],
    default=["Historical Places", "Food"]
)

if st.button("Generate Travel Plan"):

    if not city.strip():
        st.warning("Please enter a destination city.")

    elif not interests:
        st.warning("Please select at least one interest.")

    else:
        st.subheader(f"Your 3-Day Trip to {city}")

        st.write(f"**Total budget:** ₹{budget:,}")
        st.write(f"**Your interests:** {', '.join(interests)}")

        daily_budget = budget / 3

        itinerary = [
            ("Day 1", "Morning: Explore a popular local landmark",
             "Afternoon: Visit a historical or cultural attraction",
             "Evening: Try local food and take a relaxed walk"),
            ("Day 2", "Morning: Explore a nature spot or temple",
             "Afternoon: Visit a museum or another local attraction",
             "Evening: Enjoy local shopping or street food"),
            ("Day 3", "Morning: Visit a place matching your interests",
             "Afternoon: Explore a local market",
             "Evening: Relax and prepare for your return")
        ]

        for day, morning, afternoon, evening in itinerary:
            st.markdown(f"### {day}")
            st.write(morning)
            st.write(afternoon)
            st.write(evening)
            st.write(f"Estimated daily budget: ₹{daily_budget:,.0f}")

        st.subheader("Estimated Budget Breakdown")

        travel = budget * 0.30
        food = budget * 0.25
        activities = budget * 0.30
        other = budget * 0.15

        st.write(f"- Transport: ₹{travel:,.0f}")
        st.write(f"- Food: ₹{food:,.0f}")
        st.write(f"- Activities: ₹{activities:,.0f}")
        st.write(f"- Other expenses: ₹{other:,.0f}")

        st.info(
            "This is a sample itinerary. Verify real locations, "
            "opening hours, travel options and prices before your trip."
        )

        st.success("Your sample travel plan is ready!")
