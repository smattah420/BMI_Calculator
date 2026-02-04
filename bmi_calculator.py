import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="BMI Calculator")

st.title("💪 BMI Calculator")

weight = st.number_input("Enter your weight (kg):", min_value=1.0, value=60.0)
height = st.number_input("Enter your height (m):", min_value=0.5, value=1.7)

if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)
    st.write(f"### Your BMI is: **{bmi:.2f}**")

    # Category
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    st.success(f"Category: {category}")

    # 🔥 Gauge Chart
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=bmi,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "BMI Gauge"},
        gauge={
            'axis': {'range': [0, 40]},
            'bar': {'color': "black"},
            'steps': [
                {'range': [0, 18.5], 'color': "#4A90E2"},
                {'range': [18.5, 24.9], 'color': "#2ECC71"},
                {'range': [25, 29.9], 'color': "#F5A623"},
                {'range': [30, 40], 'color': "#D0021B"},
            ],
            'threshold': {
                'line': {'color': "black", 'width': 4},
                'thickness': 0.75,
                'value': bmi
            }
        }
    ))

    st.plotly_chart(fig, use_container_width=True)
