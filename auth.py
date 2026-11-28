"""Authentication via Google / Apple using Streamlit's native OIDC (st.login)."""

import streamlit as st

PROVIDERS = {"google": "Google", "apple": "Apple"}


def _configured_providers():
    try:
        auth_cfg = st.secrets.get("auth", {})
    except Exception:
        return []
    return [p for p in PROVIDERS if p in auth_cfg]


def initialize_session():
    """Initialize session state variables and sync with the OIDC login."""
    for key, default in (("user", None), ("user_id", None), ("authenticated", False)):
        if key not in st.session_state:
            st.session_state[key] = default

    if getattr(st.user, "is_logged_in", False) and not st.session_state.authenticated:
        from database import get_user, update_user

        provider = st.user.get("iss", "oidc")
        subject = st.user.get("sub")
        if not subject:
            return
        user = get_user(f"{provider}|{subject}")
        if user:
            update_user(user["id"], st.user.get("email"), st.user.get("name"))
            st.session_state.user = get_user(f"{provider}|{subject}")
            st.session_state.user_id = user["id"]
            st.session_state.authenticated = True


def logout():
    """Logout the current user."""
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.user_id = None
    if getattr(st.user, "is_logged_in", False):
        st.logout()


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
    """Render the login page with Google / Apple sign-in buttons."""
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("## 💪 Workout Tracker")
        st.markdown("### Sign in")

        providers = _configured_providers()
        if providers:
            for p in providers:
                if st.button(f"Continue with {PROVIDERS[p]}", key=f"login_{p}", use_container_width=True):
                    st.login(p)
        else:
            st.warning(
                "No login provider configured. Add `[auth]` settings for "
                "`google` and/or `apple` to `.streamlit/secrets.toml` "
                "(see DEPLOYMENT.md)."
            )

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
