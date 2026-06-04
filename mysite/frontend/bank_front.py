import streamlit as st
import requests


def check_bank():
    api_url = 'http://127.0.0.1:8005/predict'

    st.title('Bank Project')

    age = st.number_input('Возраст', min_value=0, max_value=100, value=20, step=5)
    gender = st.selectbox('Пол', ['male', 'female'])
    education = st.selectbox('Обучение', ['Associate', 'Bachelor', 'Doctorate', 'High School', 'Master'])
    income = st.number_input('Доход', min_value=0, step=500)
    emp_exp = st.number_input('Стаж', min_value=0, step=1)
    home_owner = st.selectbox('Жилье', ['OTHER', 'OWN', 'RENT', 'MORTGAGE'])
    amnt = st.number_input('Запрашиваимое сумма кредита', min_value=0, step=500)
    intent = st.selectbox('Цель кредита',
                          ['DEBTCONSOLIDATTION', 'EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE'])
    int_rate = st.number_input('Кредитнaя ставка', min_value=0.0)
    p_income = st.number_input('Доход  и  кредит', min_value=0.0)
    cred_hist = st.number_input('История кредита', min_value=0)
    c_score = st.number_input('Кредитный балл')
    previous_loan = st.selectbox('Прошлый кредит', ['Yes', 'No'])

    bank_data = {
        'person_age': age,
        'person_gender': gender,
        'person_education': education,
        'person_income': income,
        'person_emp_exp': emp_exp,
        'person_home_ownership': home_owner,
        'loan_amnt': amnt,
        'loan_intent': intent,
        'loan_int_rate': int_rate,
        'loan_percent_income': p_income,
        'cb_person_cred_hist_length': cred_hist,
        'credit_score': c_score,
        'previous_loan_defaults_on_file': previous_loan
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=bank_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result.get('Predict')}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')