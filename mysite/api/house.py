from fastapi import APIRouter
import joblib
from mysite.database.schema import HouseSchema


model = joblib.load('mysite/ml_models/model (1).pkl')
scaler = joblib.load('mysite/ml_models/scaler (2).pkl')

house_router = APIRouter(prefix='/house', tags=['House'])


@house_router.post('/predict/')
async def predict_h(house: HouseSchema):
    house_dict = house.dict()

    neighborhood = house_dict.pop('Neighborhood')
    neighborhood_1_0 = [
        1 if neighborhood == 'Blueste' else 0,
        1 if neighborhood == 'BrDale' else 0,
        1 if neighborhood == 'BrkSide' else 0,
        1 if neighborhood == 'learCr' else 0,
        1 if neighborhood == 'CollgCr' else 0,
        1 if neighborhood == 'Crawfor' else 0,
        1 if neighborhood == 'Edwards' else 0,
        1 if neighborhood == 'Gilbert' else 0,
        1 if neighborhood == 'IDOTRR' else 0,
        1 if neighborhood == 'MeadowV' else 0,
        1 if neighborhood == 'Mitchel' else 0,
        1 if neighborhood == 'NAmes ' else 0,
        1 if neighborhood == 'NPkVill' else 0,
        1 if neighborhood == 'NWAmes' else 0,
        1 if neighborhood == 'NoRidge' else 0,
        1 if neighborhood == 'NridgHt' else 0,
        1 if neighborhood == 'OldTown' else 0,
        1 if neighborhood == 'SWISU' else 0,
        1 if neighborhood == 'Sawyer' else 0,
        1 if neighborhood == 'Somerst' else 0,
        1 if neighborhood == 'Somerst' else 0,
        1 if neighborhood == 'StoneBr' else 0,
        1 if neighborhood == 'Timber' else 0,
        1 if neighborhood == 'Veenker' else 0,

    ]

    data = list(house_dict.values()) + neighborhood_1_0

    scaler_data = scaler.transform([data])
    print(model.predict(scaler_data))
    pred = model.predict(scaler_data)[0]
    return {'predict': round(pred, 2)}
