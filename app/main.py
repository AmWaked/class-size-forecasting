"""Streamlit entry point for the Class Size Forecasting application."""

import pandas as pd
import streamlit as st
import numpy as np

from models.markov import MarkovModel
from models.markov_model import states, transition_matrix
from app.input_validation import validate_all
from app.visualization import forecast_chart_data
from app.forecast import build_forecast

from app.markov_forecast import (
    courses,
    passing_rates,
    build_transition_matrix,
    predict_enrollment
)

from models.markov_branching_practice import (
    forecast_branches, forecast_states, default_pass_rates
)


st.set_page_config(page_title="Class Size Forecasting", page_icon="📚", layout="wide")
st.title("Class Size Forecasting")

# --- milestone 5: joint branch completion ---
with st.expander("Milestone 5 — Joint Branch Completion", expanded=False):
    st.write(
        "Forecast enrollment using the branching Markov chain with joint "
        "completion tracking. Students who finish both CS6 and CS7 are "
        "counted in a new Done Both column. Passing rates and starting "
        "enrollment are configurable."
    )

    st.caption(
        "Done Both tracks students who have completed both branches. "
        "Done Both is included in both Done CS6 and Done CS7, so these "
        "three completion counts should not be added together. "
        "Passing rates must be between 0 and 1. Starting enrollment "
        "must be non-negative."
    )

    st.write("Course passing rates")

    m5_rate_courses = list(default_pass_rates.keys())
    m5_rate_cols_top = st.columns(4)
    m5_rate_cols_bottom = st.columns(3)

    m5_pass_rates = {}
    for i, course in enumerate(m5_rate_courses):
        col = m5_rate_cols_top[i] if i < 4 else m5_rate_cols_bottom[i - 4]
        with col:
            m5_pass_rates[course] = st.number_input(
                course,
                min_value=0.0,
                max_value=1.0,
                value=default_pass_rates[course],
                step=0.05,
                format="%.2f",
                key=f"m5_rate_{course}",
            )

    st.write("Starting enrollment by course")

    m5_enroll_courses = ["CS1", "CS2", "CS3"]
    m5_enroll_cols = st.columns(3)

    m5_initial = []
    for i, course in enumerate(m5_enroll_courses):
        with m5_enroll_cols[i]:
            m5_initial.append(st.number_input(
                course,
                min_value=0,
                value=100,
                step=10,
                key=f"m5_enroll_{course}",
            ))

    m5_semesters = st.number_input(
        "Semesters to forecast",
        min_value=1,
        max_value=12,
        value=4,
        step=1,
        key="m5_semesters",
    )

    if st.button("Generate Joint Completion Forecast"):
        try:
            results = forecast_branches(
                int(m5_semesters),
                pass_rates=m5_pass_rates,
                initial_students=m5_initial + [0],
            )

            forecast_df = pd.DataFrame(results, columns=forecast_states)
            forecast_df.index = range(1, int(m5_semesters) + 1)
            forecast_df.index.name = "Semester"

            st.subheader("Projected Enrollment")
            st.dataframe(forecast_df)
            st.line_chart(forecast_df)

        except (ValueError, TypeError) as error:
            st.error(str(error))

# --- milestone 1: four-state baseline model ---
with st.expander("Milestone 1 — Four-State Baseline", expanded=False):
    st.write(
        "Enter the current enrollment in each course-plan state to forecast enrollment "
        "over the next several semesters."
    )
    st.caption(
        "Forecasts use fixed transition probabilities: 20% remain in each course state "
        "and 80% advance to the next state; students in Done remain there."
    )

    with st.form("enrollment_forecast"):
        st.write("Initial enrollment by state")
        enrollment_columns = st.columns(len(states))
        initial_enrollment = {}
        for column, state in zip(enrollment_columns, states):
            with column:
                initial_enrollment[state] = st.number_input(
                    state,
                    min_value=0,
                    value=0,
                    step=1,
                    key=f"initial_{state}",
                )
        semesters_ahead = st.number_input(
            "Semesters to forecast",
            min_value=1,
            max_value=12,
            value=4,
            step=1,
        )
        submitted = st.form_submit_button("Generate forecast", type="primary")

    if submitted:
        try:
            validate_all(initial_enrollment, transition_matrix, int(semesters_ahead))
            model = MarkovModel()
            model.fit(initial_enrollment)
            forecast = pd.DataFrame(
                model.predict(int(semesters_ahead)),
                columns=("State", "Semester", "Projected enrollment"),
            )
        except ValueError as error:
            st.error(str(error))
        else:
            st.subheader("Forecast results")
            st.dataframe(forecast, hide_index=True, use_container_width=True)
            st.subheader("Enrollment by semester")
            st.line_chart(
                forecast_chart_data(forecast, category_column="State"),
                y_label="Projected enrollment",
            )

# --- milestone 2: 11-course markov forecast ---
with st.expander("Milestone 2 — Course Enrollment Forecast", expanded=False):
    st.write(
        "Forecast enrollment across 11 UNO CS courses using a prerequisite-based "
        "Markov chain. Edit the progression probabilities below and generate "
        "a forecast to see how changes affect projected enrollment."
    )

    #synthetic starting enrollment used for the proof of concept
    #not derived from UNO records
    default_students = [100, 50, 30, 40, 25, 20, 15, 10, 12, 10, 8]
    num_semesters = 4

    st.caption(
        f"Starting enrollment is synthetic (total {sum(default_students)} students "
        f"across {len(courses)} courses). The forecast runs {num_semesters} semesters."
    )

    #show the starting counts so the viewer knows what goes in
    st.write("Starting enrollment by course")
    st.dataframe(
        pd.DataFrame({"Course": courses, "Students": default_students}),
        hide_index=True,
        use_container_width=True,
    )

    #build the editable probability table from the defaults
    rate_rows = []
    for course, next_courses in passing_rates.items():
        for next_course, rate in next_courses.items():
            rate_rows.append({
                "Current course": course,
                "Next course": next_course,
                "Probability": rate
            })

    rates_df = pd.DataFrame(rate_rows)

    edited_rates = st.data_editor(
        rates_df,
        hide_index=True,
        disabled=["Current course", "Next course"],
        use_container_width=True
    )

    if st.button("Generate Markov Forecast"):
        try:
            #copy defaults then overlay edits
            updated_rates = {
                course: next_courses.copy()
                for course, next_courses in passing_rates.items()
            }

            for _, row in edited_rates.iterrows():
                course = row["Current course"]
                next_course = row["Next course"]
                rate = float(row["Probability"])

                if not np.isfinite(rate) or rate < 0 or rate > 1:
                    raise ValueError(
                        f"Probability for {course} -> {next_course} must be "
                        f"between 0 and 1 (got {rate})."
                    )

                updated_rates[course][next_course] = rate

            matrix = build_transition_matrix(updated_rates)

            st.success("Transition matrix rebuilt.")
            st.dataframe(
                pd.DataFrame(matrix, index=courses, columns=courses)
            )

            students = np.array(default_students)
            predictions = predict_enrollment(students, matrix, semesters_ahead=num_semesters)

            forecast_df = pd.DataFrame(predictions, columns=courses)
            forecast_df.index = range(1, num_semesters + 1)
            forecast_df.index.name = "Semester"

            st.subheader("Projected Enrollment")
            st.dataframe(forecast_df)
            st.line_chart(forecast_df)

        except (ValueError, TypeError) as error:
            st.error(str(error))

# --- milestone 3: branching markov forecast (fixed defaults) ---
with st.expander("Milestone 3 — Branching Markov Forecast", expanded=False):
    st.write(
        "Forecast enrollment using a branching Markov chain with fixed "
        "transition probabilities. Students progress through CS1, CS2, "
        "and CS3. Each student completing CS3 then enters both branches: "
        "CS4 → CS6 and CS5 → CS7."
    )

    st.caption(
        "Transition probabilities are fixed. Starting enrollment is 100 students "
        "in each of CS1, CS2, and CS3. Each student completing CS3 enters both "
        "branches, so the row values can sum to more than the starting population. "
        "Done CS6 and Done CS7 are separate branch-completion counts, not course "
        "enrollments."
    )

    m3_semesters = st.number_input(
        "Semesters to forecast",
        min_value=1,
        max_value=12,
        value=4,
        step=1,
        key="m3_semesters",
    )

    if st.button("Generate Branching Forecast"):
        try:
            results = forecast_branches(int(m3_semesters))

            forecast_df = pd.DataFrame(results, columns=forecast_states)
            forecast_df.index = range(1, int(m3_semesters) + 1)
            forecast_df.index.name = "Semester"

            st.subheader("Projected Enrollment")
            st.dataframe(forecast_df)
            st.line_chart(forecast_df)

        except (ValueError, TypeError) as error:
            st.error(str(error))

# --- milestone 4: configurable branching forecast ---
st.divider()
st.header("Milestone 4 — Configurable Branching Forecast")

st.write(
    "Forecast enrollment using a branching Markov chain with configurable "
    "passing rates and starting enrollment. Students progress through "
    "CS1, CS2, and CS3. Each student completing CS3 enters both branches: "
    "CS4 → CS6 and CS5 → CS7."
)

st.caption(
    "Passing rates must be between 0 and 1. Starting enrollment must be "
    "non-negative. Each student completing CS3 enters both branches, so "
    "row values can sum to more than the starting population. Done CS6 "
    "and Done CS7 are branch-completion counts, not course enrollments."
)

#course passing rates
st.write("Course passing rates")

rate_courses = list(default_pass_rates.keys())
rate_cols_top = st.columns(4)
rate_cols_bottom = st.columns(3)

m4_pass_rates = {}
for i, course in enumerate(rate_courses):
    col = rate_cols_top[i] if i < 4 else rate_cols_bottom[i - 4]
    with col:
        m4_pass_rates[course] = st.number_input(
            course,
            min_value=0.0,
            max_value=1.0,
            value=default_pass_rates[course],
            step=0.05,
            format="%.2f",
            key=f"m4_rate_{course}",
        )

#starting enrollment for CS1, CS2, CS3
st.write("Starting enrollment by course")

enroll_courses = ["CS1", "CS2", "CS3"]
enroll_cols = st.columns(3)

m4_initial = []
for i, course in enumerate(enroll_courses):
    with enroll_cols[i]:
        m4_initial.append(st.number_input(
            course,
            min_value=0,
            value=100,
            step=10,
            key=f"m4_enroll_{course}",
        ))

m4_semesters = st.number_input(
    "Semesters to forecast",
    min_value=1,
    max_value=12,
    value=4,
    step=1,
    key="m4_semesters",
)

if st.button("Generate Configurable Forecast"):
    try:
        results = forecast_branches(
            int(m4_semesters),
            pass_rates=m4_pass_rates,
            initial_students=m4_initial + [0],
        )

        forecast_df = pd.DataFrame(results, columns=forecast_states)
        forecast_df.index = range(1, int(m4_semesters) + 1)
        forecast_df.index.name = "Semester"

        st.subheader("Projected Enrollment")
        st.dataframe(forecast_df)
        st.line_chart(forecast_df)

    except (ValueError, TypeError) as error:
        st.error(str(error))

