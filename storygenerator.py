import streamlit as st
import pandas as pd 
import time
from google import genai

def generate_story(prompt):
    if prompt:
        msg = st.toast("Thinking...")
        time.sleep(2)
        msg = st.toast("Ready!", icon="📜")
        time.sleep(2)
        st.write(f"So you want a story on {prompt} today.")
        time.sleep(1)
        author = "ruskin bond"
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=f"Write a story inspired by{author} on the theme {prompt}")
        st.write(response.text)

# a function to pull up images goes here
# I will write this function later 

if __name__=="__main__":
    API_KEY = "AIzaSyD6587W052HWWF72IHxiHvhtsj-PJJ6zKM"   # YOUR API
    # initialize the client
    client = genai.Client(api_key=API_KEY)
    # title 
    st.title("Story Generator")
    prompt = st.chat_input("What's the theme of your story?")
    generate_story(prompt)