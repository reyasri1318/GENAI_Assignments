
import streamlit as st

st.set_page_config(
    page_title="Smart Business Idea Analyzer",
    page_icon="💡",
    layout="wide"
)

st.title("💡 Smart Business Idea Analyzer")
st.write(
    "Discover business opportunities, estimate investment "
    "and plan your startup."
)

st.divider()

# USER INPUTS
st.header("📋 Tell Us About Your Business")

col1, col2 = st.columns(2)

with col1:
    interest = st.selectbox(
        "Business Interest",
        [
            "Food and Beverages",
            "Technology",
            "Fashion",
            "Education",
            "Agriculture",
            "Beauty and Wellness"
        ]
    )

    budget = st.number_input(
        "Available Budget (₹)",
        min_value=5000,
        max_value=10000000,
        value=100000,
        step=5000
    )

    location = st.selectbox(
        "Business Location",
        ["Village", "Small Town", "City", "Online"]
    )

with col2:
    skills = st.selectbox(
        "Your Main Skill",
        [
            "Cooking",
            "Technology",
            "Communication",
            "Teaching",
            "Design",
            "Business Management"
        ]
    )

    experience = st.selectbox(
        "Business Experience",
        ["Beginner", "Some Experience", "Experienced"]
    )

    risk = st.selectbox(
        "Investment Preference",
        ["Low Risk", "Medium Risk", "High Risk"]
    )

# BUSINESS IDEA DATA
business_data = {
    "Food and Beverages": [
        ("Home Food Delivery", 0.35,
         "Busy workers need affordable homemade meals."),
        ("Healthy Snack Business", 0.25,
         "Health-conscious customers seek convenient snacks."),
        ("Bakery Business", 0.40,
         "Customers want fresh cakes and baked products."),
        ("Catering Service", 0.45,
         "Families need food for events and celebrations."),
        ("Cloud Kitchen", 0.50,
         "Customers want convenient online food ordering.")
    ],
    "Technology": [
        ("Website Development", 0.20,
         "Small businesses need an online presence."),
        ("Digital Marketing Service", 0.15,
         "Businesses need help reaching online customers."),
        ("Computer Training Centre", 0.35,
         "Students need practical digital skills."),
        ("IT Support Service", 0.20,
         "Customers need help fixing technology problems."),
        ("Online Software Service", 0.40,
         "Businesses need affordable digital tools.")
    ],
    "Fashion": [
        ("Online Clothing Store", 0.40,
         "Customers want affordable clothing choices."),
        ("Custom T-Shirt Printing", 0.30,
         "Groups need personalized clothing."),
        ("Boutique Business", 0.50,
         "Customers seek unique fashion and tailoring."),
        ("Fashion Accessories", 0.25,
         "Customers want affordable style accessories."),
        ("Tailoring Service", 0.20,
         "Customers need fitting and alteration services.")
    ],
    "Education": [
        ("Online Tuition", 0.15,
         "Students need personalized academic support."),
        ("Spoken English Classes", 0.20,
         "Learners want to improve communication skills."),
        ("Computer Training", 0.30,
         "People need practical computer knowledge."),
        ("Study Material Store", 0.25,
         "Students need accessible learning resources."),
        ("Skill Development Classes", 0.25,
         "Learners want job-ready skills.")
    ],
    "Agriculture": [
        ("Organic Vegetable Sales", 0.35,
         "Customers seek fresh locally grown vegetables."),
        ("Plant Nursery", 0.30,
         "Homes and businesses need plants."),
        ("Mushroom Farming", 0.40,
         "Food markets need alternative produce."),
        ("Compost Production", 0.25,
         "Gardeners need soil improvement products."),
        ("Farm Produce Delivery", 0.35,
         "Customers want convenient access to farm produce.")
    ],
    "Beauty and Wellness": [
        ("Home Beauty Service", 0.25,
         "Customers want convenient personal care."),
        ("Natural Soap Business", 0.30,
         "Customers seek handmade personal care products."),
        ("Fitness Coaching", 0.20,
         "People need structured fitness guidance."),
        ("Beauty Products Store", 0.40,
         "Customers want accessible beauty products."),
        ("Wellness Content Service", 0.15,
         "People seek practical wellness information.")
    ]
}

# ANALYSIS
if st.button("🚀 Analyze My Business Opportunities",
             type="primary"):

    ideas = business_data[interest]

    st.success("Your business analysis is ready!")

    st.header("🌟 Top 5 Business Opportunities")

    for i, item in enumerate(ideas, start=1):
        name, cost_ratio, problem = item

        estimated_cost = int(budget * cost_ratio)
        remaining_budget = budget - estimated_cost

        with st.expander(f"{i}. {name}", expanded=(i == 1)):
            st.write("**Customer Problem:**", problem)
            st.write("**Your Location:**", location)
            st.write("**Your Skill:**", skills)
            st.write("**Suggested Investment:**",
                     f"₹{estimated_cost:,}")
            st.write("**Budget Remaining:**",
                     f"₹{remaining_budget:,}")

            st.write(
                "**Target Customers:** Local customers, "
                "families, students or relevant online users."
            )

            st.write(
                "**Marketing Strategy:** Use WhatsApp, "
                "Instagram, local promotions and customer referrals."
            )

            st.write(
                "**Risk Management:** Start small, test demand "
                "and expand after receiving customer feedback."
            )

    # FINANCIAL ESTIMATE
    st.divider()
    st.header("💰 Investment & Profit Estimator")

    selected_cost = int(budget * 0.35)
    monthly_expenses = int(selected_cost * 0.30)
    monthly_sales = int(selected_cost * 0.65)
    estimated_profit = monthly_sales - monthly_expenses

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Example Startup Cost",
        f"₹{selected_cost:,}"
    )
    m2.metric(
        "Example Monthly Sales",
        f"₹{monthly_sales:,}"
    )
    m3.metric(
        "Example Monthly Profit",
        f"₹{estimated_profit:,}"
    )

    st.caption(
        "These are illustrative assumptions, not actual "
        "market predictions or guaranteed profits. Real results "
        "depend on demand, pricing and operating costs."
    )

    # MARKET ANALYSIS
    st.divider()
    st.header("📊 Market & Business Analysis")

    st.write("**Business Category:**", interest)
    st.write("**Location Type:**", location)
    st.write("**Founder Experience:**", experience)
    st.write("**Risk Preference:**", risk)

    if experience == "Beginner":
        st.info(
            "Beginner tip: Validate your idea with a small "
            "pilot before investing your full budget."
        )
    elif experience == "Some Experience":
        st.info(
            "Growth tip: Test two marketing channels and "
            "track which brings more customers."
        )
    else:
        st.info(
            "Expansion tip: Study customer retention, margins "
            "and repeat sales before scaling."
        )

    st.write("### Competitive Advantage")
    st.write(
        f"Use your {skills.lower()} skill to improve customer "
        "experience, service quality or product uniqueness."
    )

    # 30-DAY ROADMAP
    st.divider()
    st.header("🗓️ Your 30-Day Startup Action Plan")

    roadmap = [
        ("Days 1–7", "Research 10 potential customers and "
         "study 3 competitors."),
        ("Days 8–14", "Prepare a sample product or service "
         "and collect feedback."),
        ("Days 15–21", "Set prices, calculate real costs and "
         "create social media promotions."),
        ("Days 22–30", "Launch a small pilot, track sales "
         "and improve based on feedback.")
    ]

    for period, task in roadmap:
        st.write(f"**{period}:** {task}")

    st.warning(
        "Before investing, verify local demand, licenses, "
        "tax requirements and actual supplier costs."
    )

    st.balloons()
