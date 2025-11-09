import streamlit as st
from agent import memory_agent

st.title("Talk To Agent")
st.write("This App Demonstrates A Conversational Agent")

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

user_input=st.text_input("Ask a question: ")
if st.button("Submitt") and user_input:
    st.session_state['messages'].append({"role":"user" , "content" : user_input})
    with st.spinner("Agent is thinking. . ."):
        response=memory_agent.invoke(
            {"messages": st.session_state['messages']},
            config={"configurable": {"thread_id" : "user123"}}
        )

    agent_message=response['messages'][-1].content
    st.session_state['messages'].append({"role" : "assistant", "content" : agent_message})


for msg in st.session_state['messages']:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**Agent:** {msg['content']}")

    

