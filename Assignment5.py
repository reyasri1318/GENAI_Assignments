
import streamlit as st

st.set_page_config(
    page_title="Smart Restaurant & Meal Recommender",
    page_icon="🍽️",
    layout="wide"
)

st.title("🍽️ Smart Restaurant & Meal Recommender")
st.write(
    "Find meals that match your food preference, budget, "
    "cuisine and health goals."
)

st.divider()

# USER INPUTS
st.header("📝 Your Food Preferences")

col1, col2 = st.columns(2)

with col1:
    food_type = st.selectbox(
        "Food Preference",
        ["Vegetarian", "Non-Vegetarian", "Vegan", "Egg-Based"]
    )

    cuisine = st.selectbox(
        "Preferred Cuisine",
        ["South Indian", "North Indian", "Chinese", "Continental"]
    )

    budget = st.slider(
        "Budget per meal (₹)",
        min_value=50,
        max_value=1000,
        value=200,
        step=50
    )

with col2:
    health_goal = st.selectbox(
        "Health Goal",
        [
            "Balanced Diet",
            "Weight Management",
            "High Protein",
            "Low Oil",
            "Energy Boost"
        ]
    )

    meal_type = st.selectbox(
        "Meal Type",
        ["Breakfast", "Lunch", "Dinner", "Snack"]
    )

    calories_limit = st.slider(
        "Preferred maximum calories per meal",
        min_value=150,
        max_value=1000,
        value=600,
        step=50
    )

# SAMPLE MEAL DATABASE
meals = [
    {
        "name": "Idli with Sambar",
        "cuisine": "South Indian",
        "types": ["Vegetarian", "Vegan"],
        "meal": ["Breakfast", "Dinner"],
        "price": 70,
        "calories": 300,
        "protein": 10,
        "oil": "Low",
        "description": "Steamed idli served with lentil sambar."
    },
    {
        "name": "Masala Dosa",
        "cuisine": "South Indian",
        "types": ["Vegetarian"],
        "meal": ["Breakfast", "Dinner"],
        "price": 100,
        "calories": 420,
        "protein": 9,
        "oil": "Medium",
        "description": "Crispy dosa with potato masala."
    },
    {
        "name": "Vegetable Meals",
        "cuisine": "South Indian",
        "types": ["Vegetarian"],
        "meal": ["Lunch", "Dinner"],
        "price": 150,
        "calories": 550,
        "protein": 15,
        "oil": "Medium",
        "description": "Rice, vegetables, sambar and side dishes."
    },
    {
        "name": "Grilled Chicken with Rice",
        "cuisine": "Continental",
        "types": ["Non-Vegetarian"],
        "meal": ["Lunch", "Dinner"],
        "price": 250,
        "calories": 500,
        "protein": 35,
        "oil": "Low",
        "description": "Grilled chicken with a rice serving."
    },
    {
        "name": "Chicken Biryani",
        "cuisine": "South Indian",
        "types": ["Non-Vegetarian"],
        "meal": ["Lunch", "Dinner"],
        "price": 220,
        "calories": 650,
        "protein": 28,
        "oil": "High",
        "description": "Spiced rice served with chicken."
    },
    {
        "name": "Paneer Rice Bowl",
        "cuisine": "North Indian",
        "types": ["Vegetarian"],
        "meal": ["Lunch", "Dinner"],
        "price": 180,
        "calories": 480,
        "protein": 22,
        "oil": "Medium",
        "description": "Paneer with rice and vegetables."
    },
    {
        "name": "Chole with Roti",
        "cuisine": "North Indian",
        "types": ["Vegetarian", "Vegan"],
        "meal": ["Lunch", "Dinner"],
        "price": 140,
        "calories": 450,
        "protein": 16,
        "oil": "Medium",
        "description": "Chickpea curry served with roti."
    },
    {
        "name": "Vegetable Fried Rice",
        "cuisine": "Chinese",
        "types": ["Vegetarian", "Vegan"],
        "meal": ["Lunch", "Dinner"],
        "price": 130,
        "calories": 430,
        "protein": 9,
        "oil": "Medium",
        "description": "Rice tossed with mixed vegetables."
    },
    {
        "name": "Chicken Stir-Fry",
        "cuisine": "Chinese",
        "types": ["Non-Vegetarian"],
        "meal": ["Lunch", "Dinner"],
        "price": 230,
        "calories": 400,
        "protein": 32,
        "oil": "Low",
        "description": "Chicken with vegetables in a light stir-fry."
    },
    {
        "name": "Oats and Banana Bowl",
        "cuisine": "Continental",
        "types": ["Vegetarian", "Vegan"],
        "meal": ["Breakfast", "Snack"],
        "price": 90,
        "calories": 280,
        "protein": 8,
        "oil": "Low",
        "description": "Oats and banana for a simple meal."
    },
    {
        "name": "Boiled Eggs with Toast",
        "cuisine": "Continental",
        "types": ["Egg-Based", "Non-Vegetarian"],
        "meal": ["Breakfast", "Snack"],
        "price": 120,
        "calories": 320,
        "protein": 18,
        "oil": "Low",
        "description": "Boiled eggs served with toast."
    },
    {
        "name": "Tofu Vegetable Bowl",
        "cuisine": "Chinese",
        "types": ["Vegan", "Vegetarian"],
        "meal": ["Lunch", "Dinner"],
        "price": 190,
        "calories": 350,
        "protein": 20,
        "oil": "Low",
        "description": "Tofu and mixed vegetables."
    },
    {
        "name": "Dal with Roti",
        "cuisine": "North Indian",
        "types": ["Vegetarian", "Vegan"],
        "meal": ["Lunch", "Dinner"],
        "price": 120,
        "calories": 380,
        "protein": 15,
        "oil": "Low",
        "description": "Lentil curry with whole-wheat roti."
    },
    {
        "name": "Fruit and Nut Bowl",
        "cuisine": "Continental",
        "types": ["Vegetarian", "Vegan"],
        "meal": ["Breakfast", "Snack"],
        "price": 110,
        "calories": 250,
        "protein": 6,
        "oil": "Low",
        "description": "Seasonal fruit with a small serving of nuts."
    },
    {
        "name": "Egg Bhurji with Roti",
        "cuisine": "North Indian",
        "types": ["Egg-Based", "Non-Vegetarian"],
        "meal": ["Breakfast", "Lunch", "Dinner"],
        "price": 130,
        "calories": 400,
        "protein": 20,
        "oil": "Medium",
        "description": "Scrambled eggs with roti."
    }
]

if st.button("🔍 Find My Best Meals", type="primary"):

    # FILTER MEALS
    results = []

    for meal in meals:
        if (
            meal["cuisine"] == cuisine
            and food_type in meal["types"]
            and meal_type in meal["meal"]
            and meal["price"] <= budget
            and meal["calories"] <= calories_limit
        ):
            results.append(meal)

    # SORT BASED ON HEALTH GOAL
    if health_goal == "High Protein":
        results.sort(
            key=lambda x: x["protein"],
            reverse=True
        )
    elif health_goal == "Weight Management":
        results.sort(key=lambda x: x["calories"])
    elif health_goal == "Low Oil":
        results.sort(
            key=lambda x: (
                x["oil"] != "Low",
                x["calories"]
            )
        )
    elif health_goal == "Energy Boost":
        results.sort(
            key=lambda x: x["calories"],
            reverse=True
        )
    else:
        results.sort(key=lambda x: x["price"])

    st.divider()
    st.header("🥗 Your Recommended Meals")

    if results:
        st.success(
            f"Found {min(5, len(results))} matching meal(s)!"
        )

        for i, meal in enumerate(results[:5], start=1):
            with st.container(border=True):
                st.subheader(f"{i}. {meal['name']}")
                st.write(meal["description"])

                c1, c2, c3 = st.columns(3)

                c1.metric("Estimated Cost", f"₹{meal['price']}")
                c2.metric("Calories", f"{meal['calories']} kcal")
                c3.metric("Protein", f"{meal['protein']} g")

                st.write("**Cuisine:**", meal["cuisine"])
                st.write("**Oil Level:**", meal["oil"])

                if meal["price"] <= budget:
                    st.write("✅ Within your budget")

        st.divider()
        st.header("💡 Personalized Food Tips")

        if health_goal == "High Protein":
            st.write(
                "Include protein-rich foods such as lentils, "
                "eggs, tofu or chicken according to your preference."
            )
        elif health_goal == "Weight Management":
            st.write(
                "Consider balanced portions, vegetables and "
                "regular physical activity. Calories alone do "
                "not determine weight change."
            )
        elif health_goal == "Low Oil":
            st.write(
                "Prefer steamed, boiled, grilled or lightly "
                "cooked meals where possible."
            )
        elif health_goal == "Energy Boost":
            st.write(
                "Choose balanced meals containing carbohydrates, "
                "protein and other nutrients."
            )
        else:
            st.write(
                "Aim for variety across vegetables, fruits, "
                "whole grains and protein sources."
            )

        st.caption(
            "Prices and nutrition values are approximate examples. "
            "Actual restaurant portions and recipes vary."
        )

    else:
        st.warning(
            "No meals match all your choices. Try increasing "
            "your budget or calorie limit, or select another cuisine."
        )

st.divider()
st.caption(
    "Smart Meal Recommender | Sample-data demonstration project"
)
