from pydantic import BaseModel
from typing import List, Dict


class Patient(BaseModel):
    name: str
    age: int
    weight: str
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.married)

data = {"name": "Rishav",  'weight': '80', 'married': True, 'allergies': ['dust'], 'contact_details': {'phone': '1234'}}
patient1 = Patient(**data)
insert_patient_data(patient1)

