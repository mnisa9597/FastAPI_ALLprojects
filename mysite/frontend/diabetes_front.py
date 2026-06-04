import streamlit as st
import requests


def check_diabetes():
    api_url = 'http://127.0.0.1:8001/predict'

    st.title('Diabetes')

    pregnan = st.number_input('кол-во беременностей', min_value=0)
    glucose = st.number_input('уровень глюкозы', min_value=0)
    blood = st.number_input('диастолическое давление', min_value=0)
    skin_th = st.number_input(':толщина кожной складки', min_value=0)
    insulin = st.number_input('уровень инсулина', min_value=0)
    BMI = st.number_input('индекс массы тела', min_value=0)
    pedigree_f = st.number_input('наследственный фактор', min_value=0)
    age = st.number_input('возраст', min_value=0)

    diabet_data = {
        'Pregnancies': pregnan,
        'Glucose': glucose,
        'BloodPressure': blood,
        'SkinThickness': skin_th,
        'Insulin': insulin,
        'BMI': BMI,
        'DiabetesPedigreeFunction': pedigree_f,
        'Age': age
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=diabet_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result.get('Predict')}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')