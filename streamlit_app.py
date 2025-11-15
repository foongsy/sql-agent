import streamlit as st
from exchange_rate_agent import agent

# Page configuration
st.set_page_config(
    page_title="Exchange Rate Agent",
    page_icon="💱",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("💱 Exchange Rate Agent")
    
    st.markdown("---")
    
    st.subheader("Dataset Info")
    st.markdown("""
    - **Coverage**: 42 currency pairs
    - **Period**: 1996 - Nov 2025
    - **Source**: Yahoo Finance format
    - **Base**: All rates vs USD
    """)
    
    st.markdown("---")
    
    st.subheader("Example Questions")
    st.markdown("""
    - "What's the best day to exchange HKD to JPY in 2025?"
    - "Show me EUR volatility in the past month"
    - "Compare latest rates for JPY, HKD, and CNY"
    - "When was GBP strongest against USD in 2024?"
    """)
    
    st.markdown("---")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.caption("Powered by pydantic-ai & DuckDB")

# Main chat interface
st.title("Exchange Rate Assistant")
st.caption("Ask me anything about currency exchange rates from 1996 to 2025")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about exchange rates..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response with spinner
    with st.chat_message("assistant"):
        with st.spinner("Analyzing exchange rates..."):
            try:
                # Run the agent
                result = agent.run_sync(prompt)
                response = result.output
                
                # Display the response
                st.markdown(response)
                
                # Add assistant message to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
                
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Add a helpful initial message if chat is empty
if len(st.session_state.messages) == 0:
    st.info("👋 Hi! I'm your exchange rate assistant. Ask me questions about currency exchange rates, historical trends, volatility, or optimal exchange days.")

