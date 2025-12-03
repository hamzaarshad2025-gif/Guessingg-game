import streamlit as st
import random

st.title("🎯 Number Guessing Game")

# Initialize the random number in session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.tries = 0

st.write("I'm thinking of a number between 1 and 100. Can you guess it?")

guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

if st.button("Guess"):
    st.session_state.tries += 1

    if guess < st.session_state.number:
        st.warning("Too low! Try again.")
    elif guess > st.session_state.number:
        st.warning("Too high! Try again.")
    else:
        st.success(f"🎉 Correct! The number was {st.session_state.number}.")
        st.write(f"You guessed it in {st.session_state.tries} tries!")

        # Reset game button
        if st.button("Play again"):
            st.session_state.number = random.randint(1, 100)
            st.session_state.tries = 0
