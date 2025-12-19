from tkinter import Button

# import streamlit as st
#
# st.set_page_config(
#     page_title="My First Page",
#     page_icon="🚀",
#     layout="centered"
# )
#
# st.title("Welcome to Streamlit-Asha")
# st.subheader("This is my first Streamlit page")
#
# st.write("Streamlit turns Python into a web app.")

#----------------Button----------------
# import streamlit as st
# import time
#
# st.title("Button Events")
#
# if st.button("Show Success"):
#     st.success("Operation completed successfully!")
#
# if st.button("Show Warning"):
#     st.warning("Please check your input!")
#
# if st.button("Celebrate"):
#     st.balloons()
#
# if st.button("Snow"):
#     st.snow()
# ---------------------------------------
import streamlit as st

choice = st.radio(
    "Choose your environment",
    ["Dev", "QA", "Prod"]
)

if choice == "Dev":
    st.success("You selected Development")
elif choice == "QA":
    st.warning("You selected QA")
else:
    st.error("You selected Production")
