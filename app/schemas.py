from pydantic import BaseModel,Field

class PredictionInput(BaseModel):
    age: int = Field(ge=0,le=100)
    gender: str 
    tenure: int=Field(ge=0,le=100)
    usage_frequency: int=Field(ge=0,le=100)
    support_calls: int=Field(ge=0,le=30) 
    payment_delay:int=Field(ge=0,le=100)
    subscription_type: str 
    contract_lengeh:str
    total_spend: float=Field(ge=0,le=3000)
    last_interaction : int=Field(ge=0,le=100)



class PredictionOutput(BaseModel):
    Prediction:int
    Predicted_label:str
    Probability:float