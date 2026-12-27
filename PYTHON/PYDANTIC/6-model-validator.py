from pydantic import BaseModel, Field, model_validator
from typing import List, Optional, Annotated

class Patient(BaseModel):
        name: Annotated[str, Field(max_length=16, description="Name of the patient")]
        age: int
        weight: Annotated[int, Field(gt=0, strict=True)]
        gender: str
        married: Annotated[bool, Field(default=None, description="Marital status of the patient")]
        allergies: Optional[List[str]] = Field(max_length=5)

        @model_validator(mode='after')
        def validate_emergency_contact(cls, model):
                if model.age > 60 :
                        raise ValueError('Emergency contact should be')
                return model

def insert_patient_data(patient):
        print(patient.name)
        print(patient.age)

patient_data = {'name': 'Rishav', 'age': 85, 'weight': 81, 'gender': 'male', 'married': True, 
                'allergies': ['dust', 'smoke', 'brinjal', 'egg', 'fog']}

patient1 = Patient(**patient_data)


insert_patient_data(patient1)
