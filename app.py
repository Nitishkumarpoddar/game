import streamlit as st
import random

st.title("🎯 Guess the Number Game")
st.write("**Guess Computer 🆚 Golu**")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempt = 0
    st.session_state.game_over = False

guess = st.number_input(
    "Enter your number (1 to 100):",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Submit Guess") and not st.session_state.game_over:
    st.session_state.attempt += 1

    if guess > st.session_state.number:
        st.warning("📉 Please enter a lower number")
    elif guess < st.session_state.number:
        st.warning("📈 Please enter a higher number")
    else:
        st.success("🎉 Won Match!")
        st.info(f"✅ Total Attempts: {st.session_state.attempt}")

        # 🎈 SURPRISE BALLOONS
        st.balloons()

        st.session_state.game_over = True

if st.session_state.game_over:
    if st.button("🔄 Play Again"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempt = 0
        st.session_state.game_over = False
