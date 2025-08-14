from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

# Configure the Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

def my_output(query):
    response = model.generate_content(query)
    return response.text

# Set page config
st.set_page_config(page_title="Query_BOT")
st.header(" Query_BOT")
input=st.text_input("Input",key="input")
submit=st.button("ask your query")

if submit:
    response = my_output(input)
    st.subheader("The Response is=")
    st.write(response)