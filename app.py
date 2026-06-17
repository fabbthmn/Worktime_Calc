import streamlit as st
st.title("Work Time Calculator")
st.write("Type in your Start- and Endtimes of the day and see your hours output live !")
st.divider()
col1, col2 = st.columns(2)
with col1:
    In = st.number_input("Badge in 1", min_value=0.0,)
with col2:
    Out = st.number_input("Badge out 1", min_value=0.0,)
