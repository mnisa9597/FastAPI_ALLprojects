import streamlit as st
import requests


def check_mushrooms():
    api_url = 'http://127.0.0.1:9001/predict'

    st.title('Mushrooms')

    shape = st.selectbox('Форма шляпки', ['b', 'c', 'f', 'k', 's', 'x'])
    surface = st.selectbox('Поверхность шляпки', ['f', 'g', 's', 'y'])
    color = st.selectbox('Цвет шляпки', ['b', 'c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y'])
    bruises = st.selectbox('Синяки', ['f', 't'])
    odor = st.selectbox('Запах', ['a', 'c', 'f', 'l', 'm', 'n', 'p', 's', 'y'])
    attachment = st.selectbox('Как пластинки прикреплены', ['a', 'f'])
    spacing = st.selectbox('Расстояние', ['c', 'w'])
    size = st.selectbox('Размер', ['b', 'n'])
    g_color = st.selectbox('Цвет', ['b', 'e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y'])
    s_shape = st.selectbox('Форма ножки', ['e', 't'])
    s_root = st.selectbox('Основание ножки', ['?', 'b', 'c', 'e', 'r'])
    s_a_ring = st.selectbox('Поверхность над кольца', ['f', 'k', 's', 'y'])
    s_b_ring = st.selectbox('Поверхность под кольца', ['f', 'k', 's', 'y'])
    c_a_ring = st.selectbox('Цвет выше кольца', ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
    c_b_ring = st.selectbox('Цвет под кольцом', ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
    v_type = st.selectbox('Тип покрывала', ['p', 'u'])
    v_color = st.selectbox('Цвет покрывала', ['n', 'o', 'w', 'y'])
    ring_num = st.selectbox('Кол-во колец', ['n', 'o', 't'])
    ring_type = st.selectbox('Тип кольца', ['e', 'f', 'l', 'n', 'p'])
    p_color = st.selectbox('Цвет спор', ['b', 'h', 'k', 'n', 'o', 'r', 'u', 'w', 'y'])
    population = st.selectbox('Плотность', ['a', 'c', 'n', 's', 'v', 'y'])
    habitat = st.selectbox('Место произрастания', ['d', 'g', 'l', 'm', 'p', 'u', 'w'])

    mushrooms_data = {
        'cap_shape': shape,
        'cap_surface': surface,
        'cap_color': color,
        'bruises': bruises,
        'odor': odor,
        'gill_attachment': attachment,
        'gill_spacing': spacing,
        'gill_size': size,
        'gill_color': g_color,
        'stalk_shape': s_shape,
        'stalk_root': s_root,
        'stalk_s_a_ring': s_a_ring,
        'stalk_s_b_ring': s_b_ring,
        'stalk_c_a_ring': c_a_ring,
        'stalk_c_b_ring': c_b_ring,
        'veil_type': v_type,
        'veil_color': v_color,
        'ring_number': ring_num,
        'ring_type': ring_type,
        'spore_p_color': p_color,
        'population': population,
        'habitat': habitat
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=mushrooms_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result.get('Mushroom')}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')
