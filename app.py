import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI_Interview_Assist")
st.title("AI Interview Assistant")
st.caption("Created by : Rithika M")
role = st.selectbox("Job role",
["Python developer", "Java developer", "Data Analyst", "Full stact developer"])
difficulty = st.selectbox("Difficulty",
["Beginner", "Intermediate", "Advanced"])
with st.sidebar:
    st.header("Side Tabs")
    tab1 = st.expander("TAB 1: Your Profile")
    with tab1:
        st.write("Name : Rithika M")
        st.write("Year : Third Year")
        st.write("College : Sethu Institute of Technology")
        st.write("Self Introduction : I am a Artificial Intelligent student interested in programming and technology.")

    tab2 = st.expander("TAB 2: Project Description")
    with tab2:
        st.write("AI Interview Assistant is a web application that generates interview questions based on the selected job role and difficulty level.")
key = st.secrets["groq_api_key"]
client = Groq(api_key = key)
model = st.radio("Select Model",
["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3-32b"])
prompt = "generate 5 interview questions for the role of"+role+"with"+difficulty+"Difficulty level"
if st.button("Generate response") :
   with st.spinner("Generating interview questions..."):
      response = client.chat.completions.create(
        model = model,
        messages = [{"role": "system", "content":"You are a 10 years experienced Technical interviewer"},
                {"role":"user","content":prompt}], temperature = 0.7)
      output = response.choices[0].message.content
      st.write(output)
