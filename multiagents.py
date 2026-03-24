import streamlit as st
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

import os
from dotenv import load_dotenv

# Load env
load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

# ---------------------------
# Page config
# ---------------------------
st.set_page_config(
    page_title="AI Stock Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Multi-Agent Stock Analyzer")
st.write("Analyze stocks using Web + Finance Agents")

# ---------------------------
# Agents
# ---------------------------

web_agent = Agent(
    name="Web Agent",
    role="Search the web for information",
    model=Groq(id="qwen/qwen3-32b"),
    tools=[DuckDuckGoTools()],
    instructions="Always include sources",
    markdown=True
)

finance_agent = Agent(
    name="Finance Agent",
    role="Get financial data",
    model=Groq(id="openai/gpt-oss-120b"),
    tools=[YFinanceTools()],
    instructions="Use tables to display data",
    markdown=True
)

# ---------------------------
# User Input
# ---------------------------

query = st.text_input(
    "Enter your query:",
    placeholder="Example: Analyze Tesla, NVIDIA, Apple for long-term investment"
)

# ---------------------------
# Run button
# ---------------------------

if st.button("Analyze"):

    if query.strip() == "":
        st.warning("Please enter a query")
    else:
        with st.spinner("Running agents..."):

            # Web Agent
            web_result = web_agent.run(query)

            # Finance Agent
            finance_result = finance_agent.run(query)

        # ---------------------------
        # Output
        # ---------------------------

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🌐 Web Insights")
            st.markdown(web_result.content)

        with col2:
            st.subheader("💰 Finance Analysis")
            st.markdown(finance_result.content)
