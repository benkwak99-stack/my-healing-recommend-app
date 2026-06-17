import streamlit as st
import requests

st.title("운동 루틴 추천")

goal = st.selectbox("목표", ["다이어트", "근육 증가", "건강"])
days = st.slider("주 운동 횟수", 1, 7)
place = st.selectbox("장소", ["헬스장", "집", "야외"])

if st.button("추천 받기"):
    res = requests.post(
        "http://backend:8000/recommend",
        json={
            "goal": goal,
            "days": days,
            "place": place
        }
    )
    st.success(res.json()["result"])
