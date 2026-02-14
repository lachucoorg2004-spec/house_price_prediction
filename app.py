import joblib
import streamlit as st
import pandas as pd

import streamlit as st

st.set_page_config(
    page_title="House_Price_prediction",
    page_icon="🚀",
    layout="wide"
)

with open("RF_model.joblib","rb")as file:
    model=joblib.load(file)

df=pd.read.csv("cleaned_df.csv")

st.title("House price prediction")
st.image("house_logo.png",width=500)

with st.sidebar:
    st.tile("House Price Prediction")
    st.image("house_logo.png")

with st.container(border=True):
    col1,col2=st.columns(2)

with col1:
    location=st.selectbox("location",option=df["location"].unique())
    sqft=st.number_input("Sq.ft",min_value=300)

with col2:    
    bath=st.selectbox("Number of bathrooms",options=sorted(df["bath"].unique()))
    bhk=st.selectbox("BHK",options=sorted(df['bhk'].unque()))

def get_encoded_loc(location):
    for loc,encoded in zip(df["location"],df["encoded_loc"]):
        if location==loc:
            return encoded
        
encoded_loc=get_encoded_loc(location)

if st.button:
     inp_data=[[sqft,bath,bhk,encoded_loc]]
     pred=model.predict(inp_data)
     pred=float(f'{pred[0]:2f}')
     st.title(f"prediction price :Rs.{pred*100000}")