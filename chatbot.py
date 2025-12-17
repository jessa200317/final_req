import streamlit as st
from snowflake.snowpark import Session
import pandas as pd

st.set_page_config(page_title="Smart Dataset Chatbot", page_icon="🤖")

st.title("🤖 Smart Dataset Chatbot (Rule-Based)")


# -------------------------
# Snowflake Connection
# -------------------------
connection_parameters = {
    "account": "NMBXDLV-MQB40406",
    "user": "jessamae17",
    "password": "Jessamaeamora123",
    "warehouse": "COMPUTE_WH",
    "database": "CHATBOT_DB",
    "schema": "CHATBOT_SCHEMA"
}

session = Session.builder.configs(connection_parameters).create()

# Load dataset into pandas
df = session.table("HEART_DISEASE").to_pandas()


# -------------------------
# RULE-BASED QUESTION ENGINE
# -------------------------

def chatbot_answer(question, df):
    q = question.lower()

    # --------------------
    # 1. General statistics
    # --------------------
    if "average age" in q:
        return f"Average age: {df['AGE'].mean():.2f}"

    if "average bmi" in q:
        return f"Average BMI: {df['BMI'].mean():.2f}"

    if "average cholesterol" in q:
        return f"Average cholesterol: {df['CHOLESTEROL'].mean():.2f}"

    if "average bp" in q or "average blood pressure" in q:
        return f"Average blood pressure: {df['BLOOD_PRESSURE'].mean():.2f}"

    # --------------------
    # 2. Counts
    # --------------------
    if "how many" in q and "smoker" in q:
        return f"Number of smokers: {df[df['SMOKING'] == 1].shape[0]}"

    if "how many" in q and "diabetes" in q:
        return f"People with diabetes: {df[df['DIABETES'] == 1].shape[0]}"

    if "how many" in q and "heart disease" in q:
        return f"People with heart disease: {df[df['HEART_DISEASE'] == 1].shape[0]}"

    if "male" in q:
        return f"Males: {df[df['GENDER'] == 'Male'].shape[0]}"

    if "female" in q:
        return f"Females: {df[df['GENDER'] == 'Female'].shape[0]}"

    # --------------------
    # 3. Rates / percentages
    # --------------------
    if "rate" in q and "smoker" in q:
        smokers = df[df['SMOKING'] == 1]
        rate = smokers['HEART_DISEASE'].mean() * 100
        return f"Heart disease rate among smokers: {rate:.2f}%"

    if "rate" in q and "diabetes" in q:
        diab = df[df['DIABETES'] == 1]
        rate = diab['HEART_DISEASE'].mean() * 100
        return f"Heart disease rate among diabetes patients: {rate:.2f}%"

    if "male" in q and "heart disease" in q:
        males = df[df['GENDER'] == 'Male']
        rate = males['HEART_DISEASE'].mean() * 100
        return f"Heart disease rate for males: {rate:.2f}%"

    if "female" in q and "heart disease" in q:
        fem = df[df['GENDER'] == 'Female']
        rate = fem['HEART_DISEASE'].mean() * 100
        return f"Heart disease rate for females: {rate:.2f}%"

    # --------------------
    # 4. Min / Max
    # --------------------
    if "oldest" in q:
        return f"Oldest person age: {df['AGE'].max()}"

    if "youngest" in q:
        return f"Youngest person age: {df['AGE'].min()}"

    if "highest bmi" in q:
        return f"Highest BMI: {df['BMI'].max()}"

    if "lowest bmi" in q:
        return f"Lowest BMI: {df['BMI'].min()}"

    # --------------------
    # 5. Correlation-like logic
    # --------------------
    if "smoker" in q and "bmi" in q:
        smokers = df[df["SMOKING"] == 1]["BMI"].mean()
        nonsmokers = df[df["SMOKING"] == 0]["BMI"].mean()
        return f"Smokers BMI: {smokers:.2f}, Non-smokers BMI: {nonsmokers:.2f}"

    if "diabetes" in q and "bmi" in q:
        diab = df[df["DIABETES"] == 1]["BMI"].mean()
        nodiab = df[df["DIABETES"] == 0]["BMI"].mean()
        return f"Diabetes BMI: {diab:.2f}, Non-diabetes BMI: {nodiab:.2f}"

    if "does bmi affect heart disease" in q:
        hd = df[df["HEART_DISEASE"] == 1]["BMI"].mean()
        no_hd = df[df["HEART_DISEASE"] == 0]["BMI"].mean()
        return f"Avg BMI (heart disease): {hd:.2f}, Avg BMI (no disease): {no_hd:.2f}"

    # --------------------
    # 6. Fallback
    # --------------------
    return "I can answer questions about age, gender, BMI, blood pressure, cholesterol, smoking, diabetes, or heart disease. Try rephrasing!"


# -------------------------
# Streamlit Chat UI
# -------------------------
question = st.text_input("Ask a question:")

if st.button("Ask"):
    st.write("### Answer:")
    st.write(chatbot_answer(question, df))
