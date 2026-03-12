"""
Sprint Capacity & Story Points Calculator — Streamlit web app version
Run with:  streamlit run app.py
"""

import streamlit as st
from calculator import (
    calculate_team_capacity,
    calculate_recommended_capacity,
    calculate_story_points,
)

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Sprint Capacity Calculator",
    page_icon="📊",
    layout="centered",
)

# ---------------------------------------------------------------------------
# Title & intro
# ---------------------------------------------------------------------------
st.title("📊 Sprint Capacity & Story Points Calculator")
st.markdown(
    "Estimate your team's sprint capacity and the number of story points "
    "you can realistically commit to."
)
st.divider()

# ---------------------------------------------------------------------------
# Input section
# ---------------------------------------------------------------------------
st.subheader("⚙️ Sprint Parameters")

col1, col2 = st.columns(2)

with col1:
    sprint_length = st.number_input(
        "Sprint length (days)",
        min_value=1,
        max_value=30,
        value=10,
        step=1,
        help="Total calendar days in the sprint (e.g. 10 for a 2-week sprint).",
    )
    team_members = st.number_input(
        "Number of team members",
        min_value=1,
        max_value=50,
        value=5,
        step=1,
        help="Developers, QA, and other contributors counted toward capacity.",
    )
    productive_hours = st.number_input(
        "Productive hours per person per day",
        min_value=1.0,
        max_value=12.0,
        value=6.0,
        step=0.5,
        help="Real coding / design hours after meetings, breaks, etc.",
    )

with col2:
    working_days = st.number_input(
        "Working days in the sprint",
        min_value=1,
        max_value=30,
        value=10,
        step=1,
        help="Excludes weekends, public holidays, and planned leave.",
    )
    availability = st.slider(
        "Team availability (%)",
        min_value=10,
        max_value=100,
        value=80,
        step=5,
        help="Accounts for part-time members, vacation, sick days, etc.",
    )
    buffer = st.slider(
        "Buffer for unexpected work (%)",
        min_value=0,
        max_value=50,
        value=20,
        step=5,
        help="Reserve capacity for bugs, production incidents, and ad-hoc requests.",
    )

st.divider()

# ---------------------------------------------------------------------------
# Calculate button
# ---------------------------------------------------------------------------
if st.button("🚀 Calculate Capacity", use_container_width=True, type="primary"):

    # Convert percentage sliders to decimal fractions
    availability_fraction = availability / 100.0
    buffer_fraction = buffer / 100.0

    # Core calculations (reuses the same functions as the CLI tool)
    team_capacity = calculate_team_capacity(
        team_members=team_members,
        working_days=working_days,
        productive_hours_per_day=productive_hours,
        availability=availability_fraction,
    )
    recommended_capacity = calculate_recommended_capacity(team_capacity, buffer_fraction)
    story_points = calculate_story_points(recommended_capacity)

    # ------------------------------------------------------------------
    # Results section
    # ------------------------------------------------------------------
    st.subheader("📋 Sprint Capacity Summary")

    metric_col1, metric_col2, metric_col3 = st.columns(3)

    with metric_col1:
        st.metric(
            label="Team Capacity",
            value=f"{team_capacity:.1f} h",
            help="Raw total hours available across the whole team.",
        )

    with metric_col2:
        st.metric(
            label="Capacity after buffer",
            value=f"{recommended_capacity:.1f} h",
            delta=f"-{team_capacity - recommended_capacity:.1f} h reserved",
            delta_color="off",
            help="Hours available for planned sprint work after reserving the buffer.",
        )

    with metric_col3:
        st.metric(
            label="Estimated Story Points",
            value=f"{story_points:.0f} SP",
            help="Based on 1 SP = 4 hours of work.",
        )

    # ------------------------------------------------------------------
    # Breakdown table
    # ------------------------------------------------------------------
    st.markdown("#### Inputs used")
    st.table(
        {
            "Parameter": [
                "Sprint length",
                "Working days",
                "Team members",
                "Productive hrs/day",
                "Availability",
                "Buffer",
            ],
            "Value": [
                f"{sprint_length} days",
                f"{working_days} days",
                str(team_members),
                f"{productive_hours:.1f} h",
                f"{availability}%",
                f"{buffer}%",
            ],
        }
    )

    # ------------------------------------------------------------------
    # Formula explanation (collapsible)
    # ------------------------------------------------------------------
    with st.expander("📐 How the numbers are calculated"):
        st.markdown(
            f"""
**Team Capacity**
```
{team_members} members × {working_days} days × {productive_hours} h/day × {availability/100} availability
= {team_capacity:.1f} h
```

**Capacity after buffer**
```
{team_capacity:.1f} h × (1 − {buffer/100}) buffer
= {recommended_capacity:.1f} h
```

**Story Points**
```
{recommended_capacity:.1f} h ÷ 4 h per SP
= {story_points:.0f} SP
```
*(Assumption: 1 Story Point = 4 hours)*
            """
        )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.divider()
st.caption("Sprint Capacity & Story Points Calculator · built with Streamlit")
