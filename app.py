import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI_Interview_Assist")
st.title("AI Interview Assistant")
st.caption("Created by : Rithika M")
role = st.selectbox("Job role",
["Python developer", "Java developer", "Data Analyst", "Full stact developer"])
key = st.secrets("groq_api_key")
client = Groq(api_key = key)
prompt = "generate 5 interview questions for the role of"+role
if st.button("Fenerate response") :
  response = client.chat.completions.create(
    model = "openai-gpt-oss-120b",
    messages = [{"role": "system", "content":"You are a 10 years experienced Technical interviewer"},
                {"role":"user","content":prompt}], temperature = 0.7)
  output = response.choices[0].message.content
  st.write(output)
