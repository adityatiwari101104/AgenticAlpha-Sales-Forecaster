import streamlit as st
from main import run_predictive_agent

# --- UI Setup ---
st.title("🤖 AgenticAlpha: Predictive CFO")
st.write("Welcome! Type a sales query below to test your XGBoost model.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask about sales (e.g., Store 10 on Feb 15)"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Call your agent
    with st.spinner("Agent is reasoning..."):
        try:
            full_response = run_predictive_agent(prompt)
            # Display assistant response in chat message container
            with st.chat_message("assistant"):
                st.markdown(full_response)
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": full_response})
        except Exception as e:
            st.error(f"An error occurred: {e}")