import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

from compare import PROMPT_ENGINEERED_INSTRUCTIONS

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
)

st.set_page_config(
    page_title="Travel AI Optimization Studio",
    layout="wide",
)

st.title("✈ Travel AI Optimization Studio")

st.write(
    """
Compare:
    1. Base Model
    2. Prompt Engineered Model
    3. Fine-Tuned Model
    """
)

question = st.text_area("Enter a travel question")

if st.button("Compare Models"):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Base Model")

        base_response = client.responses.create(
            model=os.getenv("BASE_MODEL"),
            input=question,
        )

        st.write(base_response.output_text)

    with col2:
        st.subheader("Prompt Engineered")

        prompt_response = client.responses.create(
            model=os.getenv("BASE_MODEL"),
            instructions=PROMPT_ENGINEERED_INSTRUCTIONS,
            input=question,
        )

        st.write(prompt_response.output_text)

    with col3:
        st.subheader("Fine Tuned")

        fine_tuned_response = client.responses.create(
            model=os.getenv("FINE_TUNED_MODEL"),
            input=question,
        )

        st.write(fine_tuned_response.output_text)
   