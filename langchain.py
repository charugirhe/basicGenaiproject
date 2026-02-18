import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an assistant who is smart and helpful. Please answer the user's questions accurately."),
    ("user", "Question: {question}")
])

st.title("Langchain Demo with Gemma ")
input_text = st.text_input("Your question: ")

model = Ollama(model="tinyllama")      # your model name goes here

output_parser = StrOutputParser()

chain = prompt | model | output_parser

if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)