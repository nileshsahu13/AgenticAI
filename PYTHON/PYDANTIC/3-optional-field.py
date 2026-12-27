from pydantic import BaseModel
from typing import Optional



class Patient(BaseModel):
    name: str
    
    gender: Optional[str] = None

def datas(patient):
    print(patient.gender)



data = {'name': 'Rishav'}

patient1 = Patient(**data)
datas(patient1)