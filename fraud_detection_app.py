import streamlit as st
import pandas as pd
import joblib

model = joblib.load('fraud_detection_pipeline.pkl')

st.title('Fraud Detection Prediction App')
st.markdown('Please enter the transaction details and click on the predict button')
st.divider()
transaction_type = st.selectbox("Transaction Type", ['PAYMENT', 'TRANSFER', 'CASH_OUT', 'DEBIT', 'CASH_IN'])
amount = st.number_input("Amount", min_value=0.0, value=1000.0)
oldBalanceOrg = st.number_input('Old Balance (Sender)', min_value=0.0, value=10000.0)
newBalanceOrg = st.number_input('New Balance (Sender)', min_value=0.0, value=90000.0)
oldBalanceDes = st.number_input('Old Balance (Receiver)', min_value=0.0, value=50000.0)
NewBalanceDes = st.number_input('New Balance (Receiver)', min_value=0.0, value=10000.0)

if st.button("Predict"):
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg":oldBalanceOrg,
        "newbalanceOrig": newBalanceOrg,
        "oldbalanceDest":oldBalanceDes,
        "newbalanceDest": NewBalanceDes

    }])
    predection = model.predict(input_data)[0]
    st.subheader(f"Prediction: {'Fraud' if int(predection)  else 'Not Fraud'}")

    if predection == 1: st.error("This Transaction looks like a fraud")
    else :  st.success("This Transaction looks normal ")
