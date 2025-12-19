# import streamlit as st
#
#
# st.title("Hi Asha, Have a good streamlit learning journey")
# st.write("lets Start our learning journey")
# st.subheader("Day 1: Streamlit Basics")
#
# if "started" not in st.session_state:
#     st.session_state.started = False
# if st.button("Click Here to get started"):
#     st.session_state.started = True
#
#
# # st.button("Click Here to get started")
# # st.subheader("Day 2: Streamlit Basics")
# # if st.button("Click Here to get started"):
# #     st.write("Here is some basic info about the content")
#    # st.success("Click got started")
#
# if st.session_state.started:
#     st.success("Click got started")
# # initialize
# if "flag" not in st.session_state:
#     st.session_state.flag = False
#
# # event
# if st.button("Action"):
#     st.session_state.flag = True
#
# # render
# if st.session_state.flag:
#     st.success("Done")
# import streamlit as st

# st.title("Welcome to AIDEVOPS")

# st.set_page_config(page_title="DEVOPSBOT",
#     page_icon="🧊",
#     layout="wide")


# app.py — Step 1
import streamlit as st
import time
import pandas as pd

st.set_page_config(page_title="Step 1", page_icon="✅", layout="centered")

st.title("Step 1: Hello Streamlit 👋")
st.write("This page renders from a single Python script.")

st.markdown("""
- Save this file while the app is running — it auto-reloads.
- Streamlit re-runs the script **top-to-bottom** on every interaction.
""")
if st.button("Click for snow flow"):
    st.snow()

elif st.button("Click for baloons",type="primary"):
    st.balloons()
elif st.button("Click for progress bar"):
    progress = st.progress(0)
    for percent_complete in range(100):
        time.sleep(0.01)
        progress.progress(percent_complete + 1)
    time.sleep(1)
    st.empty()
    st.button("Rerun")

st.set_page_config(page_title="Step 3", page_icon="📻")
st.title("Step 3: Radio & Select")

env = st.radio("Choose environment", ["dev", "staging", "prod"], horizontal=True)
service = st.selectbox("Service", ["api", "worker", "db", "cache"])

st.write(f"You selected **{env}** → **{service}**")

if env == "prod":
    st.warning("Careful! Production environment.")
else:
    st.success("Safe to experiment here.")
st.set_page_config(page_title="Step 4", page_icon="⌨️")
st.title("Step 4: Inputs → Output")

name = st.text_input("Your name", placeholder="e.g., Asha")
years = st.number_input("Years of experience", 0, 50, 10)
confidence = st.slider("Confidence to learn Streamlit", 0, 100, 70)

if st.button("Generate Intro"):
    intro = f"Hi, I'm {name or 'Anonymous'} with {years} years; confidence {confidence}%."
    st.success(intro)
st.set_page_config(page_title="Step 5", page_icon="🧾")
st.title("Step 5: Forms & Validation")

with st.form("signup"):
    email = st.text_input("Work email")
    region = st.selectbox("Region", ["us-east-1", "eu-west-1", "me-central-1"])
    accept = st.checkbox("I accept the policy")
    submitted = st.form_submit_button("Create account")

if submitted:
    if not email or "@" not in email:
        st.error("Please enter a valid email.")
    elif not accept:
        st.warning("Please accept the policy.")
    else:
        st.success(f"Account created for {email} in {region}.")

st.set_page_config(page_title="Step 7", page_icon="📐", layout="wide")
st.title("Step 6: Layout Patterns")

with st.sidebar:
    st.header("Filters")
    project = st.text_input("Project", "platform-x")
    region = st.selectbox("Region", ["us-east-1", "eu-west-1", "me-central-1"])

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Builds", 120, "+12")
kpi2.metric("Failures", 3, "-1")
kpi3.metric("Coverage", "91.2%", "+0.4%")

tab_data, tab_settings = st.tabs(["Data", "Advanced settings"])
with tab_data:
    st.write(f"Current filters: **{project} / {region}**")
with tab_settings:
    with st.expander("Tuning"):
        st.slider("Threshold", 0, 100, 60)
        st.text_input("Notes")
st.set_page_config(page_title="Step 7", page_icon="🗂️", layout="wide")
st.title("Step 7: Upload CSV & Explore")

file = st.file_uploader("Upload a CSV", type=["csv"])
if not file:
    st.info("Upload a file to continue.")
    st.stop()

df = pd.read_csv(file)

st.subheader("Preview")
st.dataframe(df, use_container_width=True)

st.subheader("Quick chart")
numeric_cols = df.select_dtypes("number").columns.tolist()
if len(numeric_cols) >= 1:
    x = st.selectbox("X axis", df.columns, index=0)
    y = st.selectbox("Y axis (numeric)", numeric_cols, index=0)
    st.line_chart(df.set_index(x)[y])
else:
    st.warning("No numeric columns to plot.")
