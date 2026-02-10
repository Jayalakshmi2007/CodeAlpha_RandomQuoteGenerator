import streamlit as st
import random

# List of quotes (expand as needed)
quotes = [
    {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
    {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
    {"text": "The future belongs to those who believe in the beauty of their dreams.", "author": "Eleanor Roosevelt"},
    {"text": "You miss 100% of the shots you don't take.", "author": "Wayne Gretzky"},
    {"text": "The best way to predict the future is to create it.", "author": "Peter Drucker"},
    {"text": "Keep your face always toward the sunshine—and shadows will fall behind you.", "author": "Walt Whitman"}
]

# Function to get a random quote
def get_random_quote():
    return random.choice(quotes)

# Initialize session state for the current quote
if 'current_quote' not in st.session_state:
    st.session_state.current_quote = get_random_quote()

# UI Layout
st.title("Random Quote App")
st.markdown("---")  # Simple separator for minimalism

# Display the current quote
quote = st.session_state.current_quote
st.markdown(f"""
> "{quote['text']}"
>
> — {quote['author']}
""")

# Button to get a new quote
if st.button("New Quote"):
    st.session_state.current_quote = get_random_quote()
    st.rerun()  # Refresh to display the new quote immediately