import streamlit as st
import requests

st.set_page_config(
    page_title="Multi-Domain Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title(":blue[🤖 Multi-Domain Knowledge Assistant]")

with st.sidebar:
    st.header(":green[📜 History]")
    if st.button("Load History"):
        try:
            history_response = requests.get(f"http://127.0.0.1:8000/history")

            if history_response.status_code == 200:
                st.session_state.history = history_response.json()
            else:
                st.error("Failed")

        except Exception as e:
            st.error("Error")
            st.write(e)

query = st.chat_input("Ask your questions")

if query:
    with st.chat_message("user"):
        st.write(query)

    try:
        response = requests.post(f"http://127.0.0.1:8000/ask",json={"question": query})

        if response.status_code == 200:
            data = response.json()

            with st.chat_message("assistant"):
                st.write(data["answer"])
        else:
            st.error("Error from backend")

    except Exception as e:
        st.error("Error")
        st.write(e)

if "history" in st.session_state:
    st.divider()
    st.subheader("🗂 Question History")

    for item in st.session_state.history:
        st.markdown(f"**Id:** {item['id']}")
        st.markdown(f"**Question:** {item['question']}")
        st.markdown(f"**Answer:** {item['answer']}")
        st.divider()
