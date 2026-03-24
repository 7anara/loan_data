import streamlit as st
import requests

st.title('Loan')

api_url = 'http://127.0.0.1:8000/predict/predict/'

person_age = st.number_input('Age:', value=25, min_value=0)
person_income = st.number_input('Income:', value=50000, min_value=0)
person_emp_exp = st.number_input('Employment Experience (years):', value=2, min_value=0)
loan_amnt = st.number_input('Loan Amount:', value=10000, min_value=0)
loan_int_rate = st.number_input('Loan Interest Rate:', value=10.0, format='%.1f')
loan_percent_income = st.number_input('Loan Percent Income:', value=0.2, format='%.2f')
cb_person_cred_hist_length = st.number_input('Credit History Length:', value=3, min_value=0)
credit_score = st.number_input('Credit Score:', value=600, min_value=0)

person_gender = st.selectbox('Gender:', ['male', 'female'])
person_education = st.selectbox('Education:', ['Bachelor', 'Doctorate', 'High School', 'Master', 'Associate'])
person_home_ownership = st.selectbox('Home Ownership:', ['MORTGAGE', 'OTHER', 'OWN', 'RENT'])
loan_intent = st.selectbox('Loan Intent:', ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE', 'DEBTCONSOLIDATION'])
previous_loan_defaults_on_file = st.selectbox('Previous Loan Defaults:', ['Yes', 'No'])

credit_data = {
    "person_age": int(person_age),
    "person_income": int(person_income),
    "person_emp_exp": int(person_emp_exp),
    "loan_amnt": int(loan_amnt),
    "loan_int_rate": float(loan_int_rate),
    "loan_percent_income": float(loan_percent_income),
    "cb_person_cred_hist_length": int(cb_person_cred_hist_length),
    "credit_score": int(credit_score),
    "person_gender": person_gender,
    "person_education": person_education,
    "person_home_ownership": person_home_ownership,
    "loan_intent": loan_intent,
    "previous_loan_defaults_on_file": previous_loan_defaults_on_file
}

if st.button('Predict'):
    try:
        response = requests.post(api_url, json=credit_data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            approved = result.get('approved')

            if approved:
                st.success('True')
            else:
                st.error('False')
        else:
            st.error(f'API Error: {response.status_code} — {response.text}')
    except requests.exceptions.RequestException as e:
        st.error(f'Failed to connect to API: {e}')