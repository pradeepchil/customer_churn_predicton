#-Import Modular Machines
from src.data_ingestion import ingest_data
from src.data_tranformation import transform_data
from src.model_trainer import train_model
from pathlib import Path


def run_training_pipeline():
    print('--Starting ML Pipeline--🔰')

    #-Path Configuration
    BASE_DIR = Path(__file__).resolve().parent

    RAW_DATA_PATH = BASE_DIR/'datasets'/'customer_churn_dataset.csv'
    CLEANED_DATA_PATH = BASE_DIR/'cleaned_data'/'cleaned_data.csv'
    ENCODER_SAVE_PATH = BASE_DIR/'models'/'encoders.pkl'
    MODEL_SAVE_PATH = BASE_DIR / 'models'/'model.pkl'

    #-Data Ingestion -> Import and clean the raw data and saves cleaned_data.csv
    df=ingest_data(
        input_path = RAW_DATA_PATH, 
        output_path = CLEANED_DATA_PATH
    )

    #-Transform Data - Encodes the categorical columns and save encoder pkl file
    X_train,X_test,y_train,y_test = transform_data(
        df = df,
        target_column= 'churn',
        encoder_save_path=ENCODER_SAVE_PATH
    )

    #-Model training - train the model and savel model as pkl file
    train_model(
        X_train=X_train,
        y_train = y_train,
        model_save_path=MODEL_SAVE_PATH
    )

    print('--Pipeline Execution Finished--✅')


if __name__=='__main__':
    run_training_pipeline()