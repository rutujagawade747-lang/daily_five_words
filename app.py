import streamlit as st 
import main 

st.title("Daily five words")
st.write("improve your english vocabulary every day!!")
name =st.text_input("enter your name ")

if name :
    st.write(f"welcome {name}")

if st.button("Start learning") :
    st.success("Lets ;earn 5 new words todays!")

st.subheader("Today's vocabulary ")
col1,col2,col3,col4,col5=st.columns(5)
with col1:
    st.subheader("1.curious")

with col2:
    st.subheader("2.efficient")  

with col3:
    st.subheader("3.humble")

with col4:
    st.subheader("4.rsilient")
with col5:
    st.subheader("5.optimal")    


st.header("Practice your word")
st.title("curious")
st.text("Meaning:eager to learn or known something ")
st.text("Example:She is curious about aritificial intelligence  ")
sentence = st.text_input("Write a sentence using 'curious'\n Enter your sentence")
st.button("submit sentence")
