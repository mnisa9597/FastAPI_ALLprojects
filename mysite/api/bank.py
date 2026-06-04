from fastapi import APIRouter
import joblib
from mysite.database.schema import BankSchema


model = joblib.load('mysite/ml_models/model_b.pkl')
scaler = joblib.load('mysite/ml_models/scaler_b.pkl')

bank_router = APIRouter(prefix='/bank', tags=['Bank'])


@bank_router.post('/predict', response_model=dict)
async def predict_bank(bank: BankSchema):
    bank_data = bank.dict()



    person_gender = bank_data.pop('person_gender')
    person_gender_1_0 = [
        1 if person_gender == 'male' else 0
    ]

    person_education = bank_data.pop('person_education')
    person_education_1_0 = [
        1 if person_education == 'Bachelor' else 0,
        1 if person_education == 'Doctorate' else 0,
        1 if person_education == 'High School' else 0,
        1 if person_education == 'Master' else 0
    ]

    person_home_ownership = bank_data.pop('person_home_ownership')
    person_home_ownership_1_0 = [
        1 if person_home_ownership == 'OTHER' else 0,
        1 if person_home_ownership == 'OWN' else 0,
        1 if person_home_ownership == 'RENT' else 0
    ]

    loan_intent = bank_data.pop('loan_intent')
    loan_intent_1_0 = [
        1 if loan_intent == 'EDUCATION' else 0,
        1 if loan_intent == 'HOMEIMPROVEMENT' else 0,
        1 if loan_intent == 'MEDICAL' else 0,
        1 if loan_intent == 'PERSONAL' else 0,
        1 if loan_intent == 'VENTURE' else 0,
    ]


    previous_loan_defaults_on_file = bank_data.pop('previous_loan_defaults_on_file')
    previous_loan_defaults_on_file_1_0 = [
        1 if previous_loan_defaults_on_file == 'Yes' else 0
    ]

    data = list(bank_data.values()) + person_gender_1_0 + person_education_1_0 +person_home_ownership_1_0 + loan_intent_1_0 + previous_loan_defaults_on_file_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = 'Approved' if pred == 1 else 'Rejected'
    return {'Predict': new_data}