# app.py

import streamlit as st
import pandas as pd

from planner import create_plan
from query_builder_v2 import build_query
from chart_recommendor import recommend_chart
from chart_renderer import create_chart
from insight_generator import generate_insight
from result_formatter import format_result


st.set_page_config(
    page_title="AI Data Analyst",
    layout="wide"
)

st.title("📊 AI Data Analyst Agent")

df = pd.read_csv(
    "data/SampleSuperstore.csv"
)

question = st.text_input(
    "Ask a business question"
)

if st.button("Analyze"):

    with st.spinner("Analyzing..."):

        try:

            # PLAN

            plan = create_plan(
                question,
                df.columns.tolist()
            )

            st.subheader(
                "Query Plan"
            )

            st.json(plan)

            # QUERY

            query = build_query(plan)

            st.subheader(
                "Generated Query"
            )

            st.code(query)

            # EXECUTION

            result = eval(query)

            st.subheader(
                "Result"
            )

            st.write(result)

            # CHART

            chart_config = recommend_chart(
                plan
            )

            fig = create_chart(
                result,
                chart_config
            )

            if fig is not None:

                st.subheader(
                    "Visualization"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            # INSIGHTS

            insight = generate_insight(
                question,
                format_result(result)
            )

            st.subheader(
                "AI Insight"
            )

            st.markdown(
                insight
            )

        except Exception as e:

            st.error(
                str(e)
            )