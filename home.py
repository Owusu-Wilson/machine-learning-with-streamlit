import streamlit as st


st.header("UG Machine Learning")
# Define your pages
def home():
    st.title("Home Page")
    st.write("Welcome to the home page!")

def about():
    st.title("About Page")
    st.write("This is the about page.")

def contact():
    st.title("Contact Page")
    st.write("Here is how you can contact us.")

# Dictionary of pages
pages = {
    "Analysis": home,
    "Classification A": about,
    "Claassification B": contact
}

# Sidebar navigation
st.sidebar.title("Navigation")
selection = st.sidebar.selectbox("Go to", list(pages.keys()))

# Display the selected page
pages[selection]()
