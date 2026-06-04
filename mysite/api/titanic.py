from fastapi import APIRouter
import joblib
import numpy as np
from mysite.database.schema import TitanicSchema


model = joblib.load('mysite/ml_models/model_tit.pkl')
scaler = joblib.load('mysite/ml_models/scaler_tit.pkl')


titanic_router = APIRouter(prefix='/titanic', tags=['Titanic'])


@titanic_router.post('/predict')
async def titanic_predict(titanic: TitanicSchema):
    titanic_data = titanic.dict()

    new_gender = titanic_data.pop('Sex')
    gender_1_0 = [
        1 if new_gender == 'female' else 0
    ]

    new_embarked = titanic_data.pop('Embarked')
    embarked_1_0 = [
        1 if new_embarked == 'Q' else 0,
        1 if new_embarked == 'S' else 0,
    ]

    data = list(titanic_data.values()) + gender_1_0 + embarked_1_0
    data = np.array(data).reshape(1, -1)
    scaled_data = scaler.transform(data)
    pred = model.predict(scaled_data)[0]
    pred_label = {1: 'Alive' , 0: 'Died'}
    return {'Person': pred_label[pred]}