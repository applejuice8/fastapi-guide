from fastapi import FastAPI
from pydantic import BaseModel, field_validator, model_validator, computed_field, ConfigDict
from datetime import date


# ---------------------------------------------------------------------------
# Nested model
# ---------------------------------------------------------------------------
class Student(BaseModel): pass

class Teacher(BaseModel):
    students: list[Student]


# ---------------------------------------------------------------------------
# Field validator
# ---------------------------------------------------------------------------
class Product(BaseModel):
    name: str

    @field_validator('name', mode='before')
    @classmethod
    def uppercase_name(cls, v: str) -> str:
        return v.upper() if isinstance(v, str) else v
    
    # Run after type coersion (v is definitely str)
    @field_validator('name')    # mode='after'
    @classmethod
    def uppercase_name(cls, v: str) -> str:
        return v.upper()


# ---------------------------------------------------------------------------
# Model validator (Validate relationship between multiple fields)
# ---------------------------------------------------------------------------
class Trip(BaseModel):
    start_date: date
    end_date: date

    @model_validator(mode='after')
    def check_dates(self):
        if self.end_date <= self.start_date:
            raise ValueError('Start must come before end')
        return self


# ---------------------------------------------------------------------------
# Computed field
# ---------------------------------------------------------------------------
class Invoice(BaseModel):
    subtotal: float
    tax_rate: float

    @computed_field
    @property
    def tax(self) -> float:
        return self.subtotal * self.tax_rate


# ---------------------------------------------------------------------------
# Model config
# ---------------------------------------------------------------------------
class StrictInvoice(BaseModel):
    model_config = ConfigDict(extra='forbid')   # Default 'ignore'


# ---------------------------------------------------------------------------
# Usage
# ---------------------------------------------------------------------------
app = FastAPI()
app.get('/')
async def home(product: Product):
    return
