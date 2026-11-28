"""Simple fixed-user (Roshan / Anuja / Anish) login."""

import streamlit as st

USERS = ["Roshan", "Anuja", "Anish"]


def initialize_session():
    """Initialize session state variables."""
    for key, default in (("user", None), ("user_id", None), ("authenticated", False)):
        if key not in st.session_state:
            st.session_state[key] = default


def _login_as(name: str):
    from database import get_user, update_user

    user = get_user(f"user|{name.lower()}")
    update_user(user["id"], None, name)
    st.session_state.user = get_user(f"user|{name.lower()}")
    st.session_state.user_id = user["id"]
    st.session_state.authenticated = True


def logout():
    """Logout the current user."""
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.user_id = None


def is_authenticated() -> bool:
    """Check if user is authenticated."""
    return st.session_state.get("authenticated", False)


def get_current_user():
    """Get the current authenticated user."""
    if is_authenticated():
        return st.session_state.user
    return None


def get_current_user_id() -> int:
    """Get the current user's ID."""
    if is_authenticated():
        return st.session_state.user_id
    return None


def render_login_page() -> bool:
    """Render the login page with a button per user."""
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("## 💪 Workout Tracker")
        st.markdown("### Sign in")

        for name in USERS:
            if st.button(f"Continue as {name}", key=f"login_{name}", use_container_width=True):
                _login_as(name)
                st.rerun()

        st.markdown("---")
        st.markdown(
            """
            **Features:**
            - 📊 Track your daily workouts
            - 📈 Monitor your progress
            - 💪 Follow 21-week muscle building plans
            - 📝 Log exercises, sets, and reps
            """
        )

    return False


def render_logout_button():
    """Render logout button in sidebar."""
    if is_authenticated():
        user = get_current_user()
        if st.sidebar.button("🚪 Logout"):
            logout()
            st.rerun()

        return True
    return False
