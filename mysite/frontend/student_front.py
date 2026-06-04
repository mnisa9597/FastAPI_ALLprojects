import streamlit as st
import requests

def check_student():
    api_url = 'http://127.0.0.1:8000/predict'

    st.title('Student Performance')

    gender = st.selectbox('Пол', ['male', 'female'])
    race = st.selectbox('Этническая группа', ['group A', 'group B', 'group C', 'group D', 'group E'])
    parent = st.selectbox('Образование Родителей',
                          ["associate's degree", "bachelor's degree", 'high school', "master's degree", 'some college',
                           'some high school'])
    lunch = st.selectbox('Тип питания', ['standard', 'free/reduced'])
    test = st.selectbox('Курс подготовки', ['completed', 'none'])
    math = st.number_input('Баллы по матиматике', min_value=0, max_value=100)
    read = st.number_input('Баллы по чтению', min_value=0, max_value=100)

    student_data = {
        'gender': gender,
        'race_ethnicity': race,
        'parent_education': parent,
        'lunch': lunch,
        'test_preparation': test,
        'math_score': math,
        'reading_score': read
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=student_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result.get('predict')}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')