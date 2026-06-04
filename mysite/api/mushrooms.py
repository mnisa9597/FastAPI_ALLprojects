from fastapi import APIRouter
import joblib
from mysite.database.schema import MushroomsSchema


cap_shape_list = ['b', 'c', 'f', 'k', 's', 'x']
cap_surface_list = ['f', 'g', 's', 'y']
cap_color_list = ['b', 'c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
bruises_list = ['f', 't']
odor_list = ['a', 'c', 'f', 'l', 'm', 'n', 'p', 's', 'y']
gill_attachment_list = ['a', 'f']
gill_spacing_list = ['c', 'w']
gill_size_list = ['b', 'n']
gill_color_list = ['b', 'e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y']
stalk_shape_list = ['e', 't']
stalk_root_list = ['?', 'b', 'c', 'e', 'r']
stalk_s_a_ring_list = ['f', 'k', 's', 'y']
stalk_s_b_ring_list = ['f', 'k', 's', 'y']
stalk_c_a_ring_list = ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
stalk_c_b_ring_list = ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
veil_type_list = ['p']
veil_color_list = ['n', 'o', 'w', 'y']
ring_number_list = ['n', 'o', 't']
ring_type_list = ['e', 'f', 'l', 'n', 'p']
spore_p_color_list = ['b', 'h', 'k', 'n', 'o', 'r', 'u', 'w', 'y']
population_list = ['a', 'c', 'n', 's', 'v', 'y']
habitat_list = ['d', 'g', 'l', 'm', 'p', 'u', 'w']


model = joblib.load('mysite/ml_models/model_m.pkl')
scaler = joblib.load('mysite/ml_models/scaler_m.pkl')

mushrooms_router = APIRouter(prefix='/mushrooms', tags=['Mushrooms'])


@mushrooms_router.post('/predict', response_model=dict)
async def predict_mushroom(mushroom: MushroomsSchema):
    mushroom_data = mushroom.dict()


    cap_shape = mushroom_data.pop('cap_shape')
    cap_shape_1_0 = [
        1 if cap_shape == i else 0 for i in cap_shape_list
    ]

    cap_surface = mushroom_data.pop('cap_surface')
    cap_surface_1_0 = [
        1 if cap_surface == i else 0 for i in cap_surface_list
    ]

    cap_color = mushroom_data.pop('cap_color')
    cap_color_1_0 = [
        1 if cap_color == i else 0 for i in cap_color_list
    ]

    bruises = mushroom_data.pop('bruises')
    bruises_1_0 = [
        1 if bruises == i else 0 for i in bruises_list
    ]

    odor = mushroom_data.pop('odor')
    odor_1_0 = [
        1 if odor == i else 0 for i in odor_list
    ]

    gill_attachment = mushroom_data.pop('gill_attachment')
    gill_attachment_1_0 = [
        1 if gill_attachment == i else 0 for i in gill_attachment_list
    ]

    gill_spacing = mushroom_data.pop('gill_spacing')
    gill_spacing_1_0 = [
        1 if gill_spacing == i else 0 for i in gill_spacing_list
    ]

    gill_size = mushroom_data.pop('gill_size')
    gill_size_1_0 = [
        1 if gill_size == i else 0 for i in gill_size_list
    ]

    gill_color = mushroom_data.pop('gill_color')
    gill_color_1_0 = [
        1 if gill_color == i else 0 for i in gill_color_list
    ]

    stalk_shape = mushroom_data.pop('stalk_shape')
    stalk_shape_1_0 = [
        1 if stalk_shape == i else 0 for i in stalk_shape_list
    ]

    stalk_root = mushroom_data.pop('stalk_root')
    stalk_root_1_0 = [
        1 if stalk_root == i else 0 for i in stalk_root_list
    ]

    stalk_s_a_ring = mushroom_data.pop('stalk_s_a_ring')
    stalk_s_a_ring_1_0 = [
        1 if stalk_s_a_ring == i else 0 for i in stalk_s_a_ring_list
    ]

    stalk_s_b_ring = mushroom_data.pop('stalk_s_b_ring')
    stalk_s_b_ring_1_0 = [
        1 if stalk_s_b_ring == i else 0 for i in stalk_s_b_ring_list
    ]

    stalk_c_a_ring = mushroom_data.pop('stalk_c_a_ring')
    stalk_c_a_ring_1_0 = [
        1 if stalk_c_a_ring == i else 0 for i in stalk_c_a_ring_list
    ]

    stalk_c_b_ring = mushroom_data.pop('stalk_c_b_ring')
    stalk_c_b_ring_1_0 = [
        1 if stalk_c_b_ring == i else 0 for i in stalk_c_b_ring_list
    ]

    veil_type = mushroom_data.pop('veil_type')
    veil_type_1_0 = [
        1 if veil_type == i else 0 for i in veil_type_list
    ]

    veil_color = mushroom_data.pop('veil_color')
    veil_color_1_0 = [
        1 if veil_color == i else 0 for i in veil_color_list
    ]

    ring_number = mushroom_data.pop('ring_number')
    ring_number_1_0 = [
        1 if ring_number == i else 0 for i in ring_number_list
    ]

    ring_type = mushroom_data.pop('ring_type')
    ring_type_1_0 = [
        1 if ring_type == i else 0 for i in ring_type_list
    ]

    spore_p_color = mushroom_data.pop('spore_p_color')
    spore_p_color_1_0 = [
        1 if spore_p_color == i else 0 for i in spore_p_color_list
    ]

    population = mushroom_data.pop('population')
    population_1_0 = [
        1 if population == i else 0 for i in population_list
    ]

    habitat = mushroom_data.pop('habitat')
    habitat_1_0 = [
        1 if habitat == i else 0 for i in habitat_list
    ]



    data = list(mushroom_data.values()) + cap_shape_1_0 + cap_surface_1_0 + cap_color_1_0 + bruises_1_0 + odor_1_0 + gill_attachment_1_0 + gill_spacing_1_0 + gill_size_1_0 + gill_color_1_0 + stalk_shape_1_0 + stalk_root_1_0 + stalk_s_a_ring_1_0 + stalk_s_b_ring_1_0 + stalk_c_a_ring_1_0 + stalk_c_b_ring_1_0 + veil_type_1_0 + veil_color_1_0 + ring_number_1_0 + ring_type_1_0 + spore_p_color_1_0 + population_1_0 +habitat_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = {1: 'poisonous' , 0: 'edible'}
    return {'Mushroom': new_data[pred]}