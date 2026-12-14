# Import libraries
import streamlit as st  # Web interface library
import chatbot_backend as demo  # Import AI backend

# Set up the web page
st.set_page_config(page_title="Lekha Chatbot", layout="centered")

# Show title
st.title("Hi, This is Chatbot Lekha 😎")

# Create memory storage (keeps conversation history)
if 'memory' not in st.session_state:
    st.session_state.memory = demo.demo_memory()

# Create chat history list for display
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Show all previous messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

# Chat input box at bottom
input_text = st.chat_input("What is on your mind?")
if input_text:
    # Display user's message
    with st.chat_message("user"):
        st.markdown(input_text)
    st.session_state.chat_history.append({"role": "user", "text": input_text})
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):  # Show loading spinner
            try:
                # Call AI to get response
                chat_response = demo.demo_coversation(input_text, st.session_state.memory)
                # Display the response
                st.markdown(chat_response)
                # Save response to history
                st.session_state.chat_history.append({"role": "assistant", "text": chat_response})
            except Exception as e:
                # Show error if something goes wrong
                st.error(f"Error: {str(e)}")
                st.write("Please check the backend is running properly.")