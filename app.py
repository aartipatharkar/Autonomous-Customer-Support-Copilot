import streamlit as st

from src.data_loader import load_data
from src.train_model import train_model
from src.predict import predict_intent

st.title("Customer Support Copilot")

df = load_data()

model, vectorizer = train_model(df['text'])

message = st.text_input("Enter customer message")

if st.button("Predict Intent"):

    result = predict_intent(
        model,
        vectorizer,
        message
    )

    st.success(
        f"Predicted Intent Category: {result}"
    )
