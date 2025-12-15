import streamlit as st

# add a title to your app
st.title('My first Streamlit App Created by Anil Kanta')

#add some txt
st.write('Welcome! This app Calculates the square of the number.')

#create an interactive slider
st.header('slect a number')
number=st.slider('pick a number',0,100,25)

#Calculate and dispaly the result
st.subheader('Result')
squared_number=number*number
st.write(f'The Square of {number} is {squared_number}.')
