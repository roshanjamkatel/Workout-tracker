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

# Configure page
st.set_page_config(
    page_title="Workout Tracker",
    page_icon="💪",
    layout="wide",
    initial_sidebar_state="expanded",
)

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

    # Quick reference - show today's recommended exercises if plan exists
    if active_plan:
        st.markdown("---")
        st.markdown("### 📋 Today's Recommended Exercises")

        # Determine which day based on when plan was started
        plan_data = active_plan.get("plan_data", {})

        if "weeks" in plan_data:
            # Show Week 1 exercises as example
            week_1 = plan_data["weeks"].get("weeks_1_7", {})
            days = week_1.get("days", {})

            # Create tabs for each day
            if days:
                day_tabs = st.tabs([d.replace("day_", "Day ").replace("_", " ").title() for d in days.keys()])

                for tab, (day_key, day_data) in zip(day_tabs, days.items()):
                    with tab:
                        st.markdown(f"#### {day_data.get('name', 'Workout')}")
                        for ex in day_data.get("exercises", []):
                            with st.container(border=True):
                                st.markdown(f"**{ex['name']}**")
                                col1, col2, col3 = st.columns(3)
                                with col1:
                                    st.markdown(f"Sets: {ex.get('sets', 'N/A')}")
                                with col2:
                                    st.markdown(f"Reps: {ex.get('reps', 'N/A')}")
                                with col3:
                                    st.markdown(f"Rest: {ex.get('rest', '90 sec')}")
                                if ex.get("notes"):
                                    st.markdown(f"💡 {ex['notes']}")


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
# MANAGE PLANS PAGE
# ============================================================================
elif current_page == "plans":
    st.title("📋 Workout Plans")

    tab1, tab2 = st.tabs(["Select a Plan", "My Plans"])

    with tab1:
        st.markdown("### Available Sample Plans")

        for plan_key, plan_data in SAMPLE_PLANS.items():
            with st.container(border=True):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"#### {plan_data['name']}")
                    st.markdown(f"**Duration:** {plan_data['duration_weeks']} weeks")
                    st.markdown(f"**Description:** {plan_data['description']}")

                    # Show first week overview
                    if "weeks" in plan_data:
                        weeks = plan_data["weeks"]
                        first_phase_key = list(weeks.keys())[0]
                        first_phase = weeks[first_phase_key]

                        st.markdown(f"**Week 1-7 Focus:** {first_phase.get('focus', 'N/A')}")

                with col2:
                    if st.button(
                        "Select Plan", key=f"select_{plan_key}", use_container_width=True
                    ):
                        plan_id = save_workout_plan(
                            user_id=user_id,
                            name=plan_data["name"],
                            description=plan_data["description"],
                            duration_weeks=plan_data["duration_weeks"],
                            plan_data=plan_data,
                        )
                        st.success(f"✅ Plan selected! ID: {plan_id}")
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

