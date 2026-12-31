import streamlit as st 
import main
import json 


name =st.text_input("enter your name ")
st.title("Daily Words")
st.write(f"Welcome back,{name}")
st.write("improve your english vocabulary every day!!")

if st.button("Start learning") :
    progress_data=main.initialize_progress()
    words= main.get_daily_words(progress_data)
    if not words:
      words=main.check_previousword()
      main.save_daily_words(progress_data,words)


    st.subheader(f"Here are your 5 new Words for Day {progress_data['current_day']}!")   
    cols =st.columns(5)
    for i,word in enumerate(words):
            with cols[i]:
             st.subheader(f"{i+1}.{word}")
st.button("Let's Start")                  
    # main.get_daily_words
    # main.to_know_learned_words()
    
    # main.new_words=[]
    # st.session_state.words=main.check_previousword()
    # st.success("Lets learn 5 new words todays!")

# st.write(st.session_state.words)



      

st.header("Practice your word")

st.title("curious")
st.text("Meaning:eager to learn or known something ")
st.text("Example:She is curious about aritificial intelligence  ")
sentence = st.text_input("Write a sentence using 'curious'\n Enter your sentence")
st.button("submit sentence")
