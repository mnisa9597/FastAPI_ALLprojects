import streamlit as st
import requests

def check_house():
    api_url = 'http://127.0.0.1:8004/predict/'

    st.title('House Kg')

    area = st.number_input('Площадь', min_value=0)
    year_built = st.number_input('Год постройки', min_value=0)
    garage = st.number_input('Кол-во мест в гараже', min_value=0)
    total_sf = st.number_input('Площадь подвала', min_value=0)
    f_bath = st.number_input('Ванные', min_value=0)
    over_qual = st.number_input('Оценка качества', min_value=0)
    neighborhood = st.selectbox('Район', ['Blueste', 'BrDale', 'BrkSide', 'ClearCr',
                                          'CollgCr', 'Crawfor', 'Edwards', 'Gilbert', 'IDOTRR',
                                          'MeadowV', 'Mitchel', 'NAmes', 'NPkVill', 'NWAmes', 'NoRidge',
                                          'NridgHt', 'OldTown', 'SWISU', 'Sawyer', 'SawyerW', 'Somerst',
                                          'StoneBr', 'Timber', 'Veenker'])

    house_data = {
        'GrLivArea': area,
        'YearBuilt': year_built,
        'GarageCars': garage,
        'TotalBsmtSF': total_sf,
        'FullBath': f_bath,
        'OverallQual': over_qual,
        'Neighborhood': neighborhood
    }

    if st.button('Предсказать'):
        try:
            answer = requests.post(api_url, json=house_data, timeout=10)
            if answer.status_code == 200:
                result = answer.json()
                st.success(f'Result: {result.get('predict')}')
            else:
                st.error(f'Ошибка: {answer.status_code}')
        except requests.exceptions.RequestException:
            st.error(f'Не удалось соединиться с API')
