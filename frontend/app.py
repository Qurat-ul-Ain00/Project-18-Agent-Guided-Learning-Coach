import streamlit as st
import requests

st.title("Agent-Guided Learning Coach")

subject = st.text_input("Subject", "Python")
user_input = st.text_area("Input / Answer")

col1, col2, col3 = st.columns(3)

if col1.button("Explainer Agent"):
    res = requests.post("http://localhost:8000/explain", json={"subject": subject, "text": user_input})
    st.write(res.json().get("response", "API Error"))

if col2.button("Quiz Agent"):
    res = requests.post("http://localhost:8000/quiz", json={"subject": subject, "text": user_input})
    st.write(res.json().get("response", "API Error"))

if col3.button("Motivation Agent"):
    res = requests.post("http://localhost:8000/motivate", json={"subject": subject, "text": user_input})
    st.write(res.json().get("response", "API Error"))

st.write("---")
st.subheader("Feedback & Progress")

col4, col5 = st.columns(2)
if col4.button("Correct Answer (+1)"):
    res = requests.post("http://localhost:8000/progress", json={"subject": subject, "text": "1"})
    st.success(f"Progress updated! Total score: {res.json().get('progress', 0)}")

if col5.button("Wrong Answer (+0)"):
    st.warning("Keep trying! Ask the Explainer Agent for help.")

st.write("---")
st.subheader("Memory Tracker")
if st.button("Refresh Memory"):
    res = requests.get(f"http://localhost:8000/memory/{subject}")
    data = res.json()
    st.metric("Subject Score", data.get("progress", 0))
    for msg in data.get("history", []):
        st.markdown(f"**{msg['role'].title()}**: {msg['content']}")