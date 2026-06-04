from pydantic import BaseModel


class StudentPerformanceSchema(BaseModel):
    gender: str
    race_ethnicity: str
    parent_education: str
    lunch: str
    test_preparation: str
    math_score: int
    reading_score: int


class HouseSchema(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str


class TitanicSchema(BaseModel):
    Pclass: int
    Sex: str
    Age: int
    Fare: float
    FamilySize: int
    Embarked: str


class BankSchema(BaseModel):
    person_age: int
    person_gender: str
    person_education: str
    person_income: float
    person_emp_exp: int
    person_home_ownership: str
    loan_amnt: float
    loan_intent: str
    loan_int_rate: float
    loan_percent_income: float
    cb_person_cred_hist_length: float
    credit_score: int
    previous_loan_defaults_on_file: str


class DiabetesSchema(BankSchema):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


class AvocadoSchema(BankSchema):
    firmness: float
    hue: int
    saturation: int
    brightness: int
    color_category: str
    sound_db: int
    weight_g: int
    size_cm3: int


class MushroomsSchema(BankSchema):
    cap_shape: object
    cap_surface: object
    cap_color: object
    bruises: object
    odor: object
    gill_attachment: object
    gill_spacing: object
    gill_size: object
    gill_color: object
    stalk_shape: object
    stalk_root: object
    stalk_s_a_ring: object
    stalk_s_b_ring: object
    stalk_c_a_ring: object
    stalk_c_b_ring: object
    veil_type: object
    veil_color: object
    ring_number: object
    ring_type: object
    spore_p_color: object
    population: object
    habitat: object


class TelecomSchema(BankSchema):
    tenure: int
    MonthlyCharges: float
    TotalCharges: float
    Contract: object
    InternetService: object
    OnlineSecurity: object
    TechSupport: object
