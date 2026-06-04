import uvicorn
from fastapi import FastAPI
from mysite.api import student, house, titanic, bank, diabetes, avocado, mushrooms, telecom


all_app = FastAPI()

all_app.include_router(student.student_router)
all_app.include_router(house.house_router)
all_app.include_router(titanic.titanic_router)
all_app.include_router(bank.bank_router)
all_app.include_router(diabetes.diabetes_router)
all_app.include_router(avocado.avocado_router)
all_app.include_router(mushrooms.mushrooms_router)
all_app.include_router(telecom.telecom_router)




if __name__ == '__main__':
    uvicorn.run(all_app, host='127.0.0.1', port=9005)
