from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from config import get_google_api_key
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()


model = ChatGoogleGenerativeAI(
    model='gemini-2.5-pro',
    temperature=0.9,
    google_api_key = get_google_api_key())

st.header('Research Tool')

#input parameters
paper_input = st.text_input('Enter your paper name.')

style_input = st.selectbox('Select style type',["Beginner-Friendly", "Technnical", "Code-Oriented","Mathematical"])

length_input = st.selectbox('Select the length of your explantion',["Short(1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long(detailed explanation)"])

#loading the template
template = load_prompt('C:/Users/rohan/OneDrive/Desktop/research_tool/prompts/template.json')

prompt = template.invoke({
    'RESEARCH_PAPER_NAME':paper_input,
    'EXPLANATION_TYPE':style_input,
    'LENGTH_OF_EXPLANATION':length_input
})


if st.button('Summarize'): 
    with st.spinner("Generating summary..."):
        result = model.invoke(prompt)
    st.success("Here's the explaination !!!")
    st.write(result.content)