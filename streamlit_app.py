import streamlit as st
import pandas as pd

from app.business_engine import BusinessInsightsEngine
from app.test_cases import TEST_CASES
from app.visualization import determine_visualization


# =========================================
# CONFIGURATION
# =========================================

DEVELOPMENT_MODE = True
# True  -> predefined test cases
# False -> Gemini + MySQL


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Business Insights Assistant",
    page_icon="📊",
    layout="wide"
)


# =========================================
# INITIALIZE BUSINESS ENGINE
# =========================================

@st.cache_resource
def get_engine():
    return BusinessInsightsEngine()


engine = get_engine()


# =========================================
# DEMO / DEVELOPMENT DATA
# =========================================

def get_demo_result(question):

    question_clean = question.strip().lower()

    for test_case in TEST_CASES.values():

        if question_clean == test_case["question"].lower():

            result = {
                **test_case,
                "question": question
            }

            # Generate visualization metadata
            # using the same visualization engine
            # used by the real pipeline.
            result["visualization"] = determine_visualization(
                question,
                result["data"]
            )

            return result

    return {
        "question": question,
        "sql": None,
        "data": [],
        "insight": (
            "This question is not available in development mode. "
            "Try one of the predefined test questions."
        ),
        "visualization": None,
        "status": "no_data"
    }


# =========================================
# RESULT RENDERER
# =========================================

def display_result(result):

    status = result.get("status")

    # =====================================
    # SUCCESS
    # =====================================

    if status == "success":

        # ---------------------------------
        # Business Insight
        # ---------------------------------

        if result.get("insight"):

            st.subheader("Business Insight")

            st.write(
                result["insight"]
            )


        # ---------------------------------
        # Data
        # ---------------------------------

        if result.get("data"):

            st.subheader("Data")

            df = pd.DataFrame(
                result["data"]
            )

            st.dataframe(
                df,
                use_container_width=True
            )


            # =================================
            # DYNAMIC VISUALIZATION
            # =================================

            visualization = result.get(
                "visualization"
            )

            if visualization:

                chart_type = visualization.get(
                    "chart_type"
                )


                # -----------------------------
                # KPI
                # -----------------------------

                if chart_type == "kpi":

                    st.subheader(
                        "Key Metric"
                    )

                    value_column = visualization.get(
                        "y_axis"
                    )

                    label_column = visualization.get(
                        "label"
                    )

                    if (
                        label_column
                        and value_column
                    ):

                        label = df.iloc[0][
                            label_column
                        ]

                        value = df.iloc[0][
                            value_column
                        ]

                        st.metric(
                            label=str(label),
                            value=f"${float(value):,.2f}"
                        )

                    elif value_column:

                        value = df.iloc[0][
                            value_column
                        ]

                        st.metric(
                            label=value_column
                            .replace("_", " ")
                            .title(),

                            value=f"${float(value):,.2f}"
                        )


                # -----------------------------
                # BAR CHART
                # -----------------------------

                elif chart_type == "bar":

                    st.subheader(
                        "Visualization"
                    )

                    x_axis = visualization.get(
                        "x_axis"
                    )

                    y_axis = visualization.get(
                        "y_axis"
                    )

                    if x_axis and y_axis:

                        chart_df = df[
                            [x_axis, y_axis]
                        ].copy()

                        chart_df = chart_df.set_index(
                            x_axis
                        )

                        st.bar_chart(
                            chart_df
                        )


                # -----------------------------
                # TABLE
                # -----------------------------

                elif chart_type == "table":

                    st.subheader(
                        "Visualization"
                    )

                    st.dataframe(
                        df,
                        use_container_width=True
                    )


        # =================================
        # GENERATED SQL
        # =================================

        if result.get("sql"):

            with st.expander(
                "View generated SQL"
            ):

                st.code(
                    result["sql"],
                    language="sql"
                )


        # =================================
        # VISUALIZATION METADATA
        # =================================

        if result.get("visualization"):

            with st.expander(
                "View visualization configuration"
            ):

                st.json(
                    result["visualization"]
                )


    # =====================================
    # NO DATA
    # =====================================

    elif status == "no_data":

        st.warning(
            result.get(
                "insight",
                "No matching data was found."
            )
        )


    # =====================================
    # API ERRORS
    # =====================================

    elif status == "api_quota_error":

        st.warning(
            "The AI service has reached its current "
            "usage limit. Please try again later."
        )


    elif status == "api_timeout_error":

        st.warning(
            "The AI service took too long to respond. "
            "Please try again."
        )


    elif status == "api_connection_error":

        st.warning(
            "Could not connect to the AI service. "
            "Please check your internet connection and try again."
        )


    elif status == "api_error":

        st.error(
            "The AI service encountered an unexpected error."
        )


    # =====================================
    # SQL ERRORS
    # =====================================

    elif status == "sql_generation_error":

        st.error(
            "The system could not understand the business "
            "question well enough to generate a query."
        )


    elif status == "sql_validation_error":

        st.error(
            "The generated SQL query did not pass "
            "the safety validation."
        )


    # =====================================
    # DATABASE ERROR
    # =====================================

    elif status == "database_error":

        st.error(
            "The database could not execute the generated query."
        )


    # =====================================
    # INSIGHT ERROR
    # =====================================

    elif status == "insight_generation_error":

        st.error(
            "The data was retrieved successfully, but the "
            "business insight could not be generated."
        )

        if result.get("error"):

            with st.expander("Technical error details"):

                st.code(
                    result["error"]
                )


    # =====================================
    # UNKNOWN ERROR
    # =====================================

    else:

        st.error(
            "The system encountered an unexpected error."
        )


# =========================================
# TITLE
# =========================================

st.title(
    "Business Insights Assistant"
)

st.write(
    "Ask questions about your business data in natural language."
)


# =========================================
# NORMAL USER INPUT
# =========================================

question = st.text_input(
    "Ask a business question:",
    placeholder=(
        "e.g. Which category has the highest total sales?"
    )
)


# =========================================
# ANALYZE
# =========================================

if st.button("Analyze"):

    if not question.strip():

        st.warning(
            "Please enter a business question."
        )

    else:

        with st.spinner(
            "Analyzing your question..."
        ):

            if DEVELOPMENT_MODE:

                result = get_demo_result(
                    question
                )

            else:

                result = engine.ask(
                    question
                )

        display_result(
            result
        )


# =========================================
# DEVELOPMENT TEST MODE
# =========================================

if DEVELOPMENT_MODE:

    st.divider()

    st.subheader(
        "Development Test Mode"
    )

    selected_test = st.selectbox(
        "Select a test case:",
        list(TEST_CASES.keys())
    )

    if st.button(
        "Run Selected Test"
    ):

        test_question = TEST_CASES[
            selected_test
        ]["question"]

        result = get_demo_result(
            test_question
        )

        st.subheader(
            "Test Question"
        )

        st.write(
            test_question
        )

        display_result(
            result
        )