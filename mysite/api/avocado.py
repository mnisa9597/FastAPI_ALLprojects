from fastapi import APIRouter
import joblib
from mysite.database.schema import AvocadoSchema


model = joblib.load('mysite/ml_models/model_avc1.pkl')
scaler = joblib.load('mysite/ml_models/scaler_avc2.pkl')

avocado_router = APIRouter(prefix='/avocado', tags=['Avocado'])


@avocado_router.post('/predict/')
async def predict(avocado: AvocadoSchema):
    data = avocado.dict()

    color = data.pop('color_category')
    avocado_f = [
        1 if color == 'dark green' else 0,
        1 if color == 'green' else 0,
        1 if color == 'purple' else 0
    ]

    features = [
                   data['firmness'],
                   data['hue'],
                   data['saturation'],
                   data['brightness'],
                   data['sound_db'],
                   data['weight_g'],
                   data['size_cm3']
               ] + avocado_f


    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)[0]

    pred_labels = {
        1: 'Hard',
        2: 'Pre-conditioned',
        3: 'Breaking',
        4: 'Firm-ripe',
        5: 'Ripe',
    }
    label = pred_labels.get(int(pred), "Unknown")

    return {'Answer': label}