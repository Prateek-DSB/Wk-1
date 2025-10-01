import streamlit as st

# Set the page title
st.set_page_config(page_title="Hello World")

# Display the title
st.title("Hello World")

# Create a form for user input
with st.form("name_form"):
    first_name = st.text_input("Enter your First Name")
    second_name = st.text_input("Enter your Second Name")
    submit = st.form_submit_button("Submit")

if submit and first_name and second_name:
    st.success(
        f'Hello {first_name} {second_name}. Congratulations on creating your own Streamlit application'
    )
