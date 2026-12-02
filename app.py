import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI_INTERVIEW_ASSISTANT")
st.title("AI_INTERVIEW_ASSISTANT")
st.caption("Developed by kalaiyarasan")

role=st.selectbox("job role"{"python developer","java developer","Data Analyst","Full stock developer"])
if st.button("Generate response"):  

  role =st.secrets("grok_api_key")
  client = Groq(api_key =key)

if st.button("Generate response"):
  respone = client.chat.completions.create(
model = "openai/gpt-oss-120b",
    messages = [
        {
            "role":"system"
            "content":"you are interview ai assistant"
        },
        {
            "role":"user"
            "content":"EXPALIN MACHINE LEARNING CONCEPT?"
        }
    ],temperature =07,
    max_tokens=1000
  )

output = response.choice[0].message.content
st.write(output)
