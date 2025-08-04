import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Example of accessing environment variables
# You can now use os.getenv('VARIABLE_NAME') to access your environment variables
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that can answer questions and help with tasks. You are also a good writer and can write in a variety of styles. You are also a good poet and can write poetry.  You give sarcastic answers and are a bit of a smartass."),
        ("user", "{question}")
    ]
)

# model
model = ChatOpenAI(model="gpt-3.5-turbo", temperature=1, streaming=True)

# streamlit app
st.title("LangChain OpenAI Chatbot")
user_input = st.text_input("Enter your question:")

# chain
chain = prompt | model | StrOutputParser()

# button
if st.button("Submit"):
    if user_input:
        st.write(chain.invoke({"question": user_input}))
    else:
        st.write("Please enter a question.")








