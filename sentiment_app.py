import streamlit as st
from textblob import TextBlob
import plotly.graph_objects as go

# App Title & Styling
st.title("🎭 AI-Based Sentiment Analyzer")
st.write("Enter any product review, tweet, or text below to analyze its emotion/sentiment.")

# User Input
user_text = st.text_area("Enter Text Here:", placeholder="Type something like 'This project is amazing!' or 'I really hated the service...'")

if st.button("Analyze Sentiment"):
    if user_text.strip() != "":
        # Sentiment Analysis Logic using TextBlob
        blob = TextBlob(user_text)
        polarity = blob.sentiment.polarity  # Range: -1 (Very Negative) to +1 (Very Positive)
        subjectivity = blob.sentiment.subjectivity

        # Determine Category
        if polarity > 0.1:
            sentiment = "Positive 😁"
            color = "green"
        elif polarity < -0.1:
            sentiment = "Negative 😡"
            color = "red"
        else:
            sentiment = "Neutral 😐"
            color = "gray"

        # Results Display
        st.subheader("Analysis Result:")
        st.markdown(f"**Overall Sentiment:** <h3 style='color: {color};'>{sentiment}</h3>", unsafe_allow_html=True)
        st.metric(label="Polarity Score (-1 to +1)", value=f"{polarity:.2f}")

        # Visualization Chart
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = polarity,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Sentiment Meter"},
            gauge = {
                'axis': {'range': [-1, 1]},
                'bar': {'color': color},
                'steps': [
                    {'range': [-1, -0.1], 'color': "#ffcccc"},
                    {'range': [-0.1, 0.1], 'color': "#e6e6e6"},
                    {'range': [0.1, 1], 'color': "#ccffcc"}
                ]
            }
        ))
        st.plotly_chart(fig)
    else:
        st.warning("Please enter some text to analyze!")