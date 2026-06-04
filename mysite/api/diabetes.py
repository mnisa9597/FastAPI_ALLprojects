from fastapi import APIRouter
import joblib
from mysite.database.schema import DiabetesSchema


model = joblib.load('mysite/ml_models/model_db.pkl')
scaler = joblib.load('mysite/ml_models/scaler_db.pkl')

diabetes_router = APIRouter(prefix='/diabetes', tags=['Diabetes'])


@diabetes_router.post('/predict', response_model=dict)
async def predict(diabetes: DiabetesSchema):
    diabetes_data = diabetes.dict()


    data = list(diabetes_data.values())

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = 'diabetes' if pred == 1 else 'no'
    return {'Predict': new_data}