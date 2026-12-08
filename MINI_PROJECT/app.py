import streamlit as st
import pandas as pd
from groq import Groq
import json

st.title("📚 Library Catalogue Search Assistant")

st.write("Find books in your library using simple search requests.")

uploaded_file = st.file_uploader(
    "Upload your library catalogue CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("CSV file uploaded successfully!")

    st.subheader("Library Catalogue Preview")
    st.dataframe(df)


client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

st.divider()

st.subheader("🤖 AI Library Search")

user_query = st.text_input(
    "Ask me to find a book:",
    placeholder="Find Python books for beginners"
)

if st.button("Search"):

    if user_query:

        prompt = f"""
        You are a library search assistant.

        Here is the library catalogue:
        {df.to_string(index=False)}

        User request: {user_query}

        Find matching books using only the catalogue.
        Do not invent books.
        Explain the matching results simply.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        st.write(response.choices[0].message.content)

    else:
        st.warning("Please enter a search request.")