import streamlit as st

from core.orchestrator import run_analysis


st.set_page_config(
    page_title="AI Process Optimizer",
    layout="wide"
)

st.title("AI Process Optimization Assistant")

st.write(
    """
    Analyze business processes using specialized AI agents.

    The system identifies:
    - operational bottlenecks
    - inefficiencies
    - automation opportunities
    - process risks
    """
)

process_input = st.text_area(
    "Describe your business process",
    height=300
)

if st.button("Analyze Process"):

    if process_input.strip() == "":
        st.warning("Please describe a process.")

    else:

        with st.spinner("AI agents are analyzing the process..."):

            results = run_analysis(process_input)

        tab1, tab2, tab3 = st.tabs([
            "Process Analysis",
            "Bottleneck Detection",
            "Automation Opportunities"
        ])

        with tab1:

            st.subheader("Process Analysis")

            st.write(results["process_analysis"])

        with tab2:

            st.subheader("Bottleneck Detection")

            st.write(results["bottleneck_analysis"])

        with tab3:

            st.subheader("Automation Opportunities")

            st.write(results["automation_analysis"])