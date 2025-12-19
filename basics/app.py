# import streamlit as st
#
# st.title("My First Streamlit App")
# st.write("Hello Asha, Streamlit is working!")
#-------------------------
# import streamlit as st
#
# st.write("Start")
#
# name = st.text_input("Enter your name")
#
# st.write("End")
#-----------------
# import streamlit as st
#
# st.write("Start")
#
# if st.button("Click Me"):
#     st.write("Button was clicked")
# else:
#     st.write("Button not clicked yet")
#
# st.write("End")
#---------------------
# import streamlit as st
#
# st.write("Start")
#
# name = st.text_input("Enter your name")
#
# if st.button("Submit"):
#     st.write("Hello", name)
#
# st.write("End")
#-------------------session state
# import streamlit as st
#
# if "submitted" not in st.session_state:
#     st.session_state.submitted = False
#
# st.write("Start")
#
# name = st.text_input("Enter your name")
#
# if st.button("Submit"):
#     st.session_state.submitted = True
#
# if st.session_state.submitted:
#     st.write("Hello", name)
#
# st.write("End")
#----------------------------------------
import streamlit as st

if "name" not in st.session_state:
    st.session_state.name = ""

if "submitted" not in st.session_state:
    st.session_state.submitted = False

st.write("Start")

st.text_input("Enter your name", key="name")

if st.button("Submit"):
    st.session_state.submitted = True

if st.session_state.submitted:
    st.write("Hello", st.session_state.name)

st.write("End")

