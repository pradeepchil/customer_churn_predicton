from fastapi import FastAPI
from app.schemas import PredictionInput,PredictionOutput
from app.engine import churn_prediction


app = FastAPI(title='Customer Churn Predition')

@app.get('/')
def home():
    return {"message":"API is Running - Predict For Result"}

@app.post('/predict',response_model=PredictionOutput)
def predict(data:PredictionInput):

    pred,label,prob = churn_prediction(data.age,data.gender,data.tenure,data.usage_frequency,
                                       data.support_calls,data.payment_delay,data.subscription_type,
                                       data.contract_length,data.total_spend,data.last_interaction
                                       )
    
    return {
            'Prediction':int(pred),
            'Predicted_label':label,
            'Probability':float(prob)
            }