import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()


API_URL = os.getenv('API_URL')

st.title("Sentiment Analysis")

text = st.text_area("Enter here")

if st.button("Analyze"):
    response = requests.post(API_URL, json={"text": text})
    data = response.json()
    st.write(f"Label: {data['label']}")
    st.write(f"score: {data['score']}")
