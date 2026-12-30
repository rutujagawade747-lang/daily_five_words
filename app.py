import streamlit as st 
import main 

st.title("Daily five words")
st.write("improve your english vocabulary every day!!")
name =st.text_input("enter your name ")

if name :
    st.write(f"welcome,{name}")

if st.button("Start learning") :
    st.success("Lets ;earn 5 new words todays!")



words = ["Keep", "Humble", "Curiosity", "Optimal", "Efficient"]

st.subheader("Today's 5 Words")

for word in words:
    st.write(word)    
       