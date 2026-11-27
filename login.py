
import streamlit as st
import time
import hashlib
import hmac

# Page Configuration
st.set_page_config(
    page_title="Login Attempt Control System",
    page_icon="",
    layout="centered"
)

# Security Settings
MAX_ATTEMPTS = 3
LOCK_TIME = 30

# Demo credentials
USERNAME = "admin"
PASSWORD_HASH = hashlib.sha256(
    "admin123".encode()
).hexdigest()

# Session State
if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "lock_until" not in st.session_state:
    st.session_state.lock_until = 0

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Header
st.title("Login Attempt Control System")
st.write("Secure Login Authentication System")

st.divider()

# Logout
if st.session_state.logged_in:
    st.success("Login Successful! Welcome Admin.")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.attempts = 0
        st.rerun()

else:
    remaining = int(
        st.session_state.lock_until - time.time()
    )

    if remaining > 0:
        st.error(
            f"Account temporarily locked. "
            f"Try again after {remaining} seconds."
        )
        time.sleep(1)
        st.rerun()

    else:
        if st.session_state.lock_until:
            st.session_state.lock_until = 0
            st.session_state.attempts = 0

        st.subheader("User Login")

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        st.info(
            f"Remaining Attempts: "
            f"{MAX_ATTEMPTS - st.session_state.attempts}"
        )

        if st.button("Login", use_container_width=True):

            if not username or not password:
                st.warning("Please enter username and password.")

            else:
                entered_hash = hashlib.sha256(
                    password.encode()
                ).hexdigest()

                valid_user = hmac.compare_digest(
                    username, USERNAME
                )

                valid_password = hmac.compare_digest(
                    entered_hash, PASSWORD_HASH
                )

                if valid_user and valid_password:
                    st.session_state.logged_in = True
                    st.session_state.attempts = 0
                    st.success("Login Successful!")
                    st.rerun()

                else:
                    st.session_state.attempts += 1

                    left = (
                        MAX_ATTEMPTS -
                        st.session_state.attempts
                    )

                    if left == 0:
                        st.session_state.lock_until = (
                            time.time() + LOCK_TIME
                        )
                        st.error(
                            "Too many failed attempts! "
                            "Account locked for 30 seconds."
                        )
                        st.rerun()
                    else:
                        st.error(
                            f"Incorrect credentials! "
                            f"{left} attempts remaining."
                        )

st.divider()
st.caption("Login Security System | Python Project")
