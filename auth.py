"""Authentication utilities for Apple Sign-In."""

import streamlit as st
from datetime import datetime, timedelta
import json
import os

# In production, use a proper Apple OAuth integration
# This is a simplified version that works with Streamlit sessions

DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"


def initialize_session():
    """Initialize session state variables."""
    if "user" not in st.session_state:
        st.session_state.user = None
    if "user_id" not in st.session_state:
        st.session_state.user_id = None
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if "demo_user_id" not in st.session_state:
        st.session_state.demo_user_id = None


def demo_login(apple_id: str, email: str = None, name: str = None):
    """Demo login for development (simulates Apple Sign-In)."""
    from database import get_user, update_user

    # Create or get user
    user = get_user(apple_id)
    if user:
        if email or name:
            update_user(user["id"], email, name)
            user = get_user(apple_id)

        st.session_state.authenticated = True
        st.session_state.user = user
        st.session_state.user_id = user["id"]
        st.session_state.demo_user_id = apple_id
        return True
    return False


def logout():
    """Logout the current user."""
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.user_id = None
    st.session_state.demo_user_id = None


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
    """Render the login page. Returns True if user successfully logged in."""
    st.set_page_config(page_title="Workout Tracker Login", layout="centered")

    # Center content
    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        st.markdown("## 💪 Workout Tracker")
        st.markdown("### Login with Apple")

        if DEMO_MODE:
            st.info("🔧 Demo Mode: Use test credentials below")

            col_a, col_b = st.columns(2)
            with col_a:
                preset = st.selectbox(
                    "Demo User",
                    [
                        "demo_user@example.com",
                        "john.doe@example.com",
                        "custom",
                    ],
                )

            if preset == "demo_user@example.com":
                apple_id = "001234.abcd.5678"
                email = "demo_user@example.com"
                name = "Demo User"
            elif preset == "john.doe@example.com":
                apple_id = "001234.abcd.5679"
                email = "john.doe@example.com"
                name = "John Doe"
            else:
                email = st.text_input("Email")
                name = st.text_input("Name")
                apple_id = st.text_input("Apple ID (or use any unique ID)")

                if not apple_id:
                    apple_id = f"custom_{email}"

            if st.button("Sign In", use_container_width=True):
                if demo_login(apple_id, email, name):
                    st.success("✅ Logged in successfully!")
                    st.rerun()
                else:
                    st.error("Login failed. Please try again.")

        else:
            # Real Apple OAuth would be integrated here
            st.warning(
                """
                **Sign in with Apple Integration Required**
                
                This app requires proper Apple OAuth setup.
                See documentation for setup instructions.
                """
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
