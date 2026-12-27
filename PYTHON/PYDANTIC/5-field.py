from pydantic import BaseModel, Field
from typing import Annotated, Optional, List

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=16, description="Name of the patient")]
    age: int
    weight: Annotated[int, Field(gt=0, strict=True)]
    gender: str
    married: Annotated[bool, Field(default=None, description="Marital status of the patient")]
    allergies: Optional[List[str]] = Field(max_length=5)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.married)

patient_data = {'name': 'Rishav', 'age': 12, 'weight': 80, 'gender': 'male', 'married': True, 
                'allergies': ['dust', 'smoke', 'brinjal', 'egg', 'fog']}

patient1 = Patient(**patient_data) 

insert_patient_data(patient1)


