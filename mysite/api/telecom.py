from fastapi import APIRouter
import joblib
from mysite.database.schema import TelecomSchema


model = joblib.load('mysite/ml_models/log_model_t.pkl')
scaler = joblib.load('mysite/ml_models/scaler__model_t.pkl')

telecom_router = APIRouter(prefix='/telecom', tags=['Telecom'])


@telecom_router.post('/predict', response_model=dict)
async def predict_telecom(telecom: TelecomSchema):
    telecom_data = telecom.dict()



    contract = telecom_data.pop('Contract')
    contract_1_0 = [
        1 if contract == 'One year' else 0,
        1 if contract == 'Two year' else 0
    ]

    service = telecom_data.pop('InternetService')
    service_1_0 = [
        1 if service == 'Fiber optic' else 0,
        1 if service == 'No' else 0
    ]

    security = telecom_data.pop('OnlineSecurity')
    security_1_0 = [
        1 if security == 'Yes' else 0,
        1 if security == 'No internet service' else 0
    ]


    support = telecom_data.pop('TechSupport')
    support_1_0 = [
        1 if support == 'Yes' else 0,
        1 if support == 'No internet service' else 0
    ]

    data = list(telecom_data.values()) + contract_1_0 + service_1_0 + security_1_0 + support_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = {1: 'Yes', 0: 'No'}
    return {'Telecom': new_data[pred]}