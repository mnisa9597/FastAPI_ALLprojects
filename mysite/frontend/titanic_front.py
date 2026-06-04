import streamlit as st
import requests


def check_titanic():
    api_url = 'http://127.0.0.1:8003/predict'

    st.title('Titanic Survived')

    pclass = st.number_input('Пкласс', min_value=0)
    sex = st.selectbox('Пол', ['male', 'female'])
    age = st.number_input('Возраст', min_value=0, step=5)
    fare = st.number_input('Стоимость проезда', min_value=0)
    familySize = st.number_input('Количества семей', min_value=0)
    embarked = st.selectbox('Отправившии на борт', ['Embarked_C', 'Embarked_Q', 'Embarked_S'])

    titanic_data = {
        'Pclass': pclass,
        'Sex': sex,
        'Age': age,
        'Fare': fare,
        'FamilySize': familySize,
        'Embarked': embarked
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=titanic_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result['Person']}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')