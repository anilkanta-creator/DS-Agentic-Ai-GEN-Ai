import streamlit as st
import pandas as pd
import numpy as np
#App title and discription
st.title('My First streamlit app')
st.write('This is my simple app')

#Interactive widgets in sidebar
st.sidebar.header('User Input Features')

#Text input

user_name=st.sidebar.text_input('what is your name?',"Anil kanta")

#Slidebar
age=st.sidebar.slider('Select your age',0,100,25)

#selectbox
favorite_color=st.sidebar.selectbox("what is your favourite color?",['Blue','red','Green','Blue'])

#mainpage Content
st.subheader(f'Welcome,{user_name}!')
st.write(f'you are{age} years old and your favourite color is {favorite_color}.')

#Displaying data
st.subheader("Here's some random data")

#Create a sample DataFrame

data=pd.DataFrame(
    np.random.randn(10,5),
    columns=('col %d'%i for i in range(5))
    
)
st.dataframe(data)

#checkbox to show / hide content
if st.checkbox('Show your data'):
    st.subheader('raw data')
    st.write(data)
    
# button to trigger an action

if st.button('Say hello'):
    st.write('Hello there!')
else:
    st.write(' Good bye') 