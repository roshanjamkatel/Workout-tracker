"""Main Streamlit app for Workout Tracker."""

import streamlit as st
from datetime import datetime, timedelta
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from database import (
    init_db,
    get_user,
    get_active_plan,
    get_all_plans,
    save_workout_plan,
    log_workout,
    get_workout_logs,
    log_progress_metric,
    get_progress_metrics,
)
from auth import initialize_session, render_login_page, is_authenticated, get_current_user, get_current_user_id, render_logout_button, logout
from workout_plans import SAMPLE_PLANS
from plan_schedule import build_schedule, current_day_number, get_start_date

# Configure page
st.set_page_config(
    page_title="Workout Tracker",
    page_icon="💪",
    layout="centered",
    initial_sidebar_state="collapsed",
)


# Mobile-first Material Design styling
st.markdown(
    """
    <style>
    .block-container { padding: 1rem 0.75rem 4rem; max-width: 720px; }
    @media (min-width: 768px) { .block-container { padding: 2rem 1.5rem; } }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 12px; box-shadow: 0 1px 3px rgba(0,0,0,.2), 0 1px 2px rgba(0,0,0,.14);
        border: none;
    }
    .stButton > button, .stFormSubmitButton > button {
        border-radius: 24px; min-height: 48px; font-weight: 600;
        text-transform: uppercase; letter-spacing: .04em;
    }
    .md-hero { background: linear-gradient(135deg,#1565c0,#42a5f5); color: #fff;
        border-radius: 16px; padding: 1.25rem; margin-bottom: 1rem;
        box-shadow: 0 4px 8px rgba(0,0,0,.25); }
    .md-hero .day { font-size: 2.2rem; font-weight: 700; line-height: 1.1; }
    .md-hero .sub { opacity: .9; font-size: .95rem; }
    .md-chip { display: inline-block; padding: 2px 12px; border-radius: 16px;
        background: #e3f2fd; color: #1565c0; font-size: .8rem; margin-right: 6px; }
    .md-chip.rest { background: #eee; color: #616161; }
    </style>
    """,
    unsafe_allow_html=True,
)

def render_workout(workout):
    st.markdown(f"#### {workout.get('name', 'Workout')}")
    for ex in workout.get("exercises", []):
        with st.container(border=True):
            st.markdown(f"**{ex['name']}**")
            st.markdown(
                f"<span class='md-chip'>{ex.get('sets', '-')} sets</span>"
                f"<span class='md-chip'>{ex.get('reps', '-')} reps</span>"
                f"<span class='md-chip'>rest {ex.get('rest', '90 sec')}</span>",
                unsafe_allow_html=True,
            )
            if ex.get("notes"):
                st.caption(f"💡 {ex['notes']}")


def render_day_card(entry):
    if entry["workout"]:
        render_workout(entry["workout"])
    else:
        st.markdown("<span class='md-chip rest'>Rest day</span> Recover and stretch.", unsafe_allow_html=True)


def render_schedule(plan_data):
    schedule = build_schedule(plan_data, get_start_date(plan_data))
    today_n = current_day_number(plan_data)
    total = len(schedule)

    if today_n < 1:
        st.info(f"Plan starts on {get_start_date(plan_data)} (Day 1).")
        today_n = 1
    elif today_n > total:
        st.success("🎉 Plan complete! Pick a new plan to keep going.")
        today_n = total
    entry = schedule[today_n - 1]
    title = entry["workout"]["name"] if entry["workout"] else "Rest day"
    st.markdown(
        f"<div class='md-hero'><div class='sub'>Today · Week {entry['week']}</div>"
        f"<div class='day'>Day {entry['day']}</div><div class='sub'>{title}</div></div>",
        unsafe_allow_html=True,
    )
    st.progress(min(today_n / total, 1.0), text=f"Day {today_n} of {total}")
    render_day_card(entry)

    st.markdown("### Full schedule")
    weeks = max(e["week"] for e in schedule)
    week = st.select_slider("Week", options=list(range(1, weeks + 1)), value=entry["week"])
    for e in (x for x in schedule if x["week"] == week):
        name = e["workout"]["name"] if e["workout"] else "Rest"
        mark = "📍 " if e["day"] == entry["day"] else ""
        with st.expander(f"{mark}Day {e['day']} · {e['date'].strftime('%a %b %d')} — {name}"):
            render_day_card(e)


# Initialize session
initialize_session()

# Initialize database
init_db()

# Render login page if not authenticated
if not is_authenticated():
    try:
        render_login_page()
    except Exception as e:
        st.error(f"❌ Login page error: {str(e)}")
        import traceback
        st.error(traceback.format_exc())
    st.stop()

# User is authenticated - render main app
try:
    user = get_current_user()
    user_id = get_current_user_id()

    # Safety check: if user object is None or incomplete, force a fresh load
    if not user or not user_id:
        st.error("❌ Session error. Please log in again.")
        logout()
        st.rerun()
except Exception as e:
    st.error(f"❌ Authentication error: {str(e)}")
    import traceback
    st.error(traceback.format_exc())
    st.stop()

# Sidebar
st.sidebar.markdown(f"### 👤 {user.get('name', 'User')}")
st.sidebar.markdown(f"**Email:** {user.get('email', 'Not set')}")
st.sidebar.markdown("---")

# Main navigation
nav_pages = {
    "📊 Dashboard": "dashboard",
    "📅 Daily Plan": "schedule",
    "🏋️ Log Workout": "log_workout",
    "📈 Progress": "progress",
    "📋 Manage Plans": "plans",
    "⚙️ Settings": "settings",
}

# Check for navigation override
if "nav_override" in st.session_state and st.session_state.nav_override:
    current_page = st.session_state.nav_override
    st.session_state.nav_override = None
    # Determine which radio option corresponds to this page
    for label, page_id in nav_pages.items():
        if page_id == current_page:
            page = label
            break
else:
    page = st.sidebar.radio("Navigation", list(nav_pages.keys()))
    # Route to pages
    current_page = nav_pages[page]

render_logout_button()

# ============================================================================
# DASHBOARD PAGE
# ============================================================================
if current_page == "dashboard":
    st.title("💪 Workout Dashboard")

    # Get active plan
    active_plan = get_active_plan(user_id)

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("### 📋 Active Plan")
            if active_plan:
                st.markdown(f"**{active_plan['name']}**")
                st.markdown(f"Duration: {active_plan['duration_weeks']} weeks")
                st.markdown(f"Set: {active_plan['created_at'][:10]}")
            else:
                st.markdown("No active plan selected")
                if st.button("Set Up Plan", key="setup_btn"):
                    st.session_state.nav_override = "plans"
                    st.rerun()

    with col2:
        with st.container(border=True):
            st.markdown("### 📊 Total Workouts Logged")
            logs = get_workout_logs(user_id)
            st.markdown(f"### {len(logs)}")
            st.markdown("All time")

    with col3:
        with st.container(border=True):
            st.markdown("### 🔥 This Week")
            today = datetime.now().date()
            week_start = today - timedelta(days=today.weekday())
            week_end = week_start + timedelta(days=6)

            week_logs = get_workout_logs(
                user_id, str(week_start), str(week_end)
            )
            st.markdown(f"### {len(week_logs)}")
            st.markdown("workouts")

    st.markdown("---")

    # Recent workouts
    st.markdown("### 📝 Recent Workouts")
    recent_logs = get_workout_logs(user_id)[:10]

    if recent_logs:
        df = pd.DataFrame(recent_logs)
        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date", ascending=False)

        # Format for display
        display_df = df[
            ["exercise_name", "sets", "reps", "weight", "date", "notes"]
        ].copy()
        display_df["date"] = display_df["date"].dt.strftime("%Y-%m-%d")
        display_df["weight"] = display_df["weight"].apply(
            lambda x: f"{x} lbs" if x else "-"
        )
        display_df = display_df.rename(
            columns={
                "exercise_name": "Exercise",
                "sets": "Sets",
                "reps": "Reps",
                "weight": "Weight",
                "date": "Date",
                "notes": "Notes",
            }
        )

        st.dataframe(display_df, use_container_width=True, hide_index=True)
    else:
        st.info("No workouts logged yet. Start by logging a workout!")

    # Quick stats
    if recent_logs:
        st.markdown("---")
        st.markdown("### 📈 Quick Stats")

        col1, col2, col3 = st.columns(3)

        with col1:
            unique_exercises = df["exercise_name"].nunique()
            st.metric("Unique Exercises", unique_exercises)

        with col2:
            total_sets = df["sets"].sum()
            st.metric("Total Sets", int(total_sets))

        with col3:
            # Average weight (excluding nulls)
            avg_weight = df[df["weight"].notna()]["weight"].mean()
            st.metric(
                "Avg Weight",
                f"{avg_weight:.1f} lbs" if avg_weight > 0 else "N/A",
            )


# ============================================================================
# LOG WORKOUT PAGE
# ============================================================================
elif current_page == "log_workout":
    st.title("🏋️ Log Your Workout")

    # Get active plan for context
    active_plan = get_active_plan(user_id)

    with st.form("workout_log_form"):
        col1, col2 = st.columns(2)

        with col1:
            exercise_name = st.text_input(
                "Exercise Name*",
                placeholder="e.g., Barbell Bench Press",
            )

        with col2:
            workout_date = st.date_input(
                "Date",
                value=datetime.now().date(),
            )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            sets = st.number_input("Sets", min_value=1, max_value=10, value=3)

        with col2:
            reps = st.number_input("Reps", min_value=1, max_value=50, value=10)

        with col3:
            weight = st.number_input(
                "Weight (lbs)",
                min_value=0.0,
                step=2.5,
                value=0.0,
            )

        with col4:
            rest_time = st.selectbox(
                "Rest Time",
                ["60 sec", "90 sec", "2 min", "2:30 min", "3 min"],
                index=1,
            )

        notes = st.text_area(
            "Notes",
            placeholder="How did it feel? Any observations?",
        )

        # Form submission
        submitted = st.form_submit_button("✅ Log Workout", use_container_width=True)

        if submitted:
            if not exercise_name.strip():
                st.error("Please enter an exercise name.")
            else:
                log_workout(
                    user_id=user_id,
                    plan_id=active_plan["id"] if active_plan else None,
                    exercise_name=exercise_name.strip(),
                    sets=int(sets),
                    reps=int(reps),
                    weight=weight if weight > 0 else None,
                    notes=notes.strip() if notes.strip() else None,
                    date=str(workout_date),
                )
                st.success(
                    f"✅ Logged {sets}x{reps} of {exercise_name}!"
                )
                st.balloons()

    if active_plan:
        st.markdown("---")
        st.markdown("### 📋 Today's Workout")
        plan_data = active_plan.get("plan_data", {})
        sched = build_schedule(plan_data, get_start_date(plan_data))
        n = min(max(current_day_number(plan_data), 1), len(sched))
        st.caption(f"Day {n}")
        render_day_card(sched[n - 1])


# ============================================================================
# PROGRESS PAGE
# ============================================================================
elif current_page == "progress":
    st.title("📈 Progress Tracking")

    tab1, tab2, tab3 = st.tabs(["Exercise Progress", "Body Metrics", "Statistics"])

    with tab1:
        st.markdown("### 🏋️ Exercise Progress")

        # Get all exercises logged
        logs = get_workout_logs(user_id)

        if logs:
            df = pd.DataFrame(logs)
            df["date"] = pd.to_datetime(df["date"])

            exercises = sorted(df["exercise_name"].unique())
            selected_exercise = st.selectbox("Select Exercise", exercises)

            # Filter data for selected exercise
            exercise_df = df[df["exercise_name"] == selected_exercise].sort_values(
                "date"
            )

            if not exercise_df.empty:
                # Weight progression chart
                if exercise_df["weight"].notna().any():
                    fig = go.Figure()

                    fig.add_trace(
                        go.Scatter(
                            x=exercise_df["date"],
                            y=exercise_df["weight"],
                            mode="lines+markers",
                            name="Weight (lbs)",
                            line=dict(color="#1f77b4", width=3),
                            marker=dict(size=10),
                        )
                    )

                    fig.update_layout(
                        title=f"{selected_exercise} - Weight Progression",
                        xaxis_title="Date",
                        yaxis_title="Weight (lbs)",
                        hovermode="x unified",
                        height=400,
                    )

                    st.plotly_chart(fig, use_container_width=True)

                # Volume progression (sets × reps)
                exercise_df["volume"] = exercise_df["sets"] * exercise_df["reps"]

                fig = go.Figure()
                fig.add_trace(
                    go.Scatter(
                        x=exercise_df["date"],
                        y=exercise_df["volume"],
                        mode="lines+markers",
                        name="Volume",
                        fill="tozeroy",
                        line=dict(color="#2ca02c", width=3),
                        marker=dict(size=10),
                    )
                )

                fig.update_layout(
                    title=f"{selected_exercise} - Volume Progression (Sets × Reps)",
                    xaxis_title="Date",
                    yaxis_title="Volume",
                    hovermode="x unified",
                    height=400,
                )

                st.plotly_chart(fig, use_container_width=True)

                # Stats for this exercise
                st.markdown("### Statistics")
                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    max_weight = exercise_df["weight"].max()
                    st.metric(
                        "Max Weight",
                        f"{max_weight:.1f} lbs"
                        if max_weight > 0
                        else "N/A",
                    )

                with col2:
                    avg_weight = exercise_df[exercise_df["weight"] > 0][
                        "weight"
                    ].mean()
                    st.metric(
                        "Avg Weight",
                        f"{avg_weight:.1f} lbs"
                        if avg_weight > 0
                        else "N/A",
                    )

                with col3:
                    total_volume = exercise_df["volume"].sum()
                    st.metric("Total Volume", int(total_volume))

                with col4:
                    num_sessions = len(exercise_df)
                    st.metric("Sessions", num_sessions)
        else:
            st.info("No workout data yet. Log some workouts to see progress!")

    with tab2:
        st.markdown("### 📊 Body Metrics")

        col1, col2 = st.columns(2)

        with col1:
            metric_type = st.selectbox("Metric Type", ["Weight", "Body Fat %", "Measurements"])

        with col2:
            value = st.number_input(f"{metric_type} Value", step=0.1)

        metric_date = st.date_input("Date")
        notes = st.text_area("Notes")

        if st.button("Log Metric", use_container_width=True):
            if value > 0:
                log_progress_metric(
                    user_id=user_id,
                    metric_type=metric_type,
                    value=value,
                    date=str(metric_date),
                    notes=notes if notes.strip() else None,
                )
                st.success(f"✅ Logged {metric_type}: {value}")
                st.rerun()
            else:
                st.error("Please enter a valid value.")

        # Display metrics
        metrics = get_progress_metrics(user_id)

        if metrics:
            st.markdown("---")
            st.markdown("### Your Metrics")

            df = pd.DataFrame(metrics)
            df["date"] = pd.to_datetime(df["date"])

            metric_types = df["metric_type"].unique()

            for metric in metric_types:
                metric_df = df[df["metric_type"] == metric].sort_values("date")

                fig = go.Figure()
                fig.add_trace(
                    go.Scatter(
                        x=metric_df["date"],
                        y=metric_df["value"],
                        mode="lines+markers",
                        name=metric,
                        line=dict(width=3),
                        marker=dict(size=10),
                    )
                )

                fig.update_layout(
                    title=f"{metric} Progress",
                    xaxis_title="Date",
                    yaxis_title=metric,
                    hovermode="x unified",
                    height=350,
                )

                st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.markdown("### 📊 Overall Statistics")

        logs = get_workout_logs(user_id)

        if logs:
            df = pd.DataFrame(logs)
            df["date"] = pd.to_datetime(df["date"])

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Total Workouts", len(df))

            with col2:
                st.metric("Unique Exercises", df["exercise_name"].nunique())

            with col3:
                total_sets = df["sets"].sum()
                st.metric("Total Sets", int(total_sets))

            with col4:
                avg_weight = df[df["weight"] > 0]["weight"].mean()
                st.metric(
                    "Avg Exercise Weight",
                    f"{avg_weight:.1f} lbs" if avg_weight > 0 else "N/A",
                )

            # Workout frequency chart
            st.markdown("---")
            st.markdown("### Workout Frequency")

            df["week"] = df["date"].dt.to_period("W")
            weekly = df.groupby("week").size().reset_index(name="count")
            weekly["week"] = weekly["week"].astype(str)

            fig = px.bar(
                weekly,
                x="week",
                y="count",
                title="Workouts Per Week",
                labels={"week": "Week", "count": "Workouts"},
            )

            st.plotly_chart(fig, use_container_width=True)

            # Top exercises
            st.markdown("---")
            st.markdown("### Top 10 Most Logged Exercises")

            top_exercises = (
                df["exercise_name"].value_counts().head(10).reset_index()
            )
            top_exercises.columns = ["Exercise", "Count"]

            fig = px.barh(top_exercises, x="Count", y="Exercise", title="")
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data to display yet.")


# ============================================================================
# DAILY PLAN PAGE
# ============================================================================
elif current_page == "schedule":
    st.title("📅 Daily Plan")
    active_plan = get_active_plan(user_id)
    if active_plan:
        st.caption(active_plan["name"])
        render_schedule(active_plan.get("plan_data", {}))
    else:
        st.info("No active plan yet. Choose one to set up your daily workouts.")
        if st.button("Browse plans"):
            st.session_state.nav_override = "plans"
            st.rerun()


# ============================================================================
# MANAGE PLANS PAGE
# ============================================================================
elif current_page == "plans":
    st.title("📋 Workout Plans")

    tab1, tab2 = st.tabs(["Select a Plan", "My Plans"])

    with tab1:
        st.markdown("### Available Sample Plans")
        start_date = st.date_input("Day 1 starts on", value=datetime.now().date())

        for plan_key, plan_data in SAMPLE_PLANS.items():
            with st.container(border=True):
                st.markdown(f"#### {plan_data['name']}")
                st.markdown(f"**Duration:** {plan_data['duration_weeks']} weeks")
                st.markdown(f"**Description:** {plan_data['description']}")

                if "weeks" in plan_data:
                    first_phase = next(iter(plan_data["weeks"].values()))
                    st.markdown(f"**Starting focus:** {first_phase.get('focus', 'N/A')}")

                if st.button("Select Plan", key=f"select_{plan_key}", use_container_width=True):
                    save_workout_plan(
                        user_id=user_id,
                        name=plan_data["name"],
                        description=plan_data["description"],
                        duration_weeks=plan_data["duration_weeks"],
                        plan_data={**plan_data, "start_date": str(start_date)},
                    )
                    st.session_state.nav_override = "schedule"
                    st.rerun()

    with tab2:
        st.markdown("### My Workout Plans")

        all_plans = get_all_plans(user_id)

        if all_plans:
            for plan in all_plans:
                with st.container(border=True):
                    col1, col2, col3 = st.columns([2, 1, 1])

                    with col1:
                        st.markdown(f"#### {plan['name']}")
                        st.markdown(f"Duration: {plan['duration_weeks']} weeks")
                        st.markdown(f"Created: {plan['created_at'][:10]}")

                        if plan["is_active"]:
                            st.success("✅ Active Plan")

                    with col2:
                        # Expandable details
                        if st.button("View Details", key=f"details_{plan['id']}"):
                            with st.expander("Full Plan Details"):
                                st.json(plan["plan_data"])

                    with col3:
                        if not plan["is_active"]:
                            if st.button("Activate", key=f"activate_{plan['id']}"):
                                save_workout_plan(
                                    user_id=user_id,
                                    name=plan["name"],
                                    description=plan["description"],
                                    duration_weeks=plan["duration_weeks"],
                                    plan_data=plan["plan_data"],
                                )
                                st.success("Plan activated!")
                                st.rerun()
        else:
            st.info("No plans yet. Select a sample plan to get started!")


# ============================================================================
# SETTINGS PAGE
# ============================================================================
elif current_page == "settings":
    st.title("⚙️ Settings")

    with st.form("settings_form"):
        st.markdown("### Account Information")

        name = st.text_input("Name", value=user.get("name") or "")
        email = st.text_input("Email", value=user.get("email") or "")

        submitted = st.form_submit_button("Save Settings", use_container_width=True)

        if submitted:
            from database import update_user

            update_user(user_id, email=email if email else None, name=name if name else None)
            st.success("✅ Settings updated!")
            st.rerun()

    st.markdown("---")
    st.markdown("### App Information")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Version:** 1.0.0")
    with col2:
        st.markdown("**Database:** SQLite")

    st.markdown("---")
    st.markdown("### Danger Zone")

    if st.button("🚨 Logout", use_container_width=True):
        logout()
        st.rerun()

