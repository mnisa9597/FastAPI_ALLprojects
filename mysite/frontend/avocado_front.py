import streamlit as st
import requests


def check_avocado():
    api_url = 'http://127.0.0.1:9000/predict'

    st.title('Avocado Project')

    firm = st.number_input('Сила сопротивления', min_value=0)
    hue = st.number_input('Цвет кожи', min_value=0)
    saturation = st.number_input('Насыщенность', min_value=0)
    bright = st.number_input('Яркость', min_value=0)
    color = st.selectbox('Категория цвета', ['black', 'purple', 'green', 'dark green'])
    sound = st.number_input('Акустический отклик', min_value=0)
    weight = st.number_input('Масса', min_value=0)
    size = st.number_input('Объем', min_value=0)

    avocado_data = {
        'firmness': firm,
        'hue': hue,
        'saturation': saturation,
        'brightness': bright,
        'color_category': color,
        'sound_db': sound,
        'weight_g': weight,
        'size_cm3': size
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=avocado_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result.get('Answer')}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')