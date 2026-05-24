import streamlit as st
import joblib
import numpy as np

# Set page configuration
st.set_page_config(layout='wide')

# Load the model and scaler
model = joblib.load('mlmodel.pkl')
scaler = joblib.load('Scaler.pkl')

# App UI
st.title('Restaurant Rating Prediction App')
st.caption('This app helps you predict a restaurant review class')
st.divider()

# User Inputs
avg_cost = st.number_input(
    'Please enter the estimated cost for two',
    min_value=50,
    value=1000,
    step=200
)

table_booking = st.checkbox('Restaurant has table booking')

online_delivery = st.selectbox(
    'Restaurant has online delivery?',
    ['Yes', 'No']
)

price_range = st.selectbox(
    'What is the price range?',
    [1, 2, 3, 4]
)

# Preprocessing
booking_status = 1 if table_booking else 0
delivery_status = 1 if online_delivery == 'Yes' else 0

# Prepare data for model
features = np.array([
    [avg_cost, booking_status, delivery_status, price_range]
])

scaled_features = scaler.transform(features)

# Prediction
predict_button = st.button('Predict the review')
st.divider()

if predict_button:
    st.snow()

    prediction = model.predict(scaled_features)[0]

    # Display result based on thresholds
    if prediction < 2.5:
        st.write('Poor')

    elif prediction < 3.5:
        st.write('Average')

    elif prediction < 4.0:
        st.write('Good')

    elif prediction < 4.5:
        st.write('Very Good')

    else:
        st.write('Excellent')