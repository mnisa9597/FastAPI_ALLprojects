import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from mysite.frontend.student_front import check_student
from mysite.frontend.house_front import check_house
from mysite.frontend.avocado_front import check_avocado
from mysite.frontend.bank_front import check_bank
from mysite.frontend.diabetes_front import check_diabetes
from mysite.frontend.mushrooms_front import check_mushrooms
from mysite.frontend.telecom_front import check_telecom
from mysite.frontend.titanic_front import check_titanic


with st.sidebar:
    name = st.radio('ML models:', ['Info', 'StudentPerformance', 'House', 'Titanic', 'Bank',
                                                'Diabetes', 'Avocado', 'Mushrooms', 'Telecom'])


if name == 'Info':
    st.title('Welcome')


elif name == 'StudentPerformance':
    check_student()

elif name == 'House':
    check_house()

elif name == 'Titanic':
    check_titanic()

elif name == 'Bank':
    check_bank()

elif name == 'Diabetes':
    check_diabetes()

elif name == 'Avocado':
    check_avocado()

elif name == 'Mushrooms':
    check_mushrooms()

elif name == 'Telecom':
    check_telecom()