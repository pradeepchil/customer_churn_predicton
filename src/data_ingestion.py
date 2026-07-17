import pandas as pd
import os

def ingest_data(input_path,output_path):

    #-Import the Dataset
    df = pd.read_csv(input_path)

    #-Data Cleaning

    #-Null Values
    df.dropna(inplace=True)

    #-Dropping Identifier
    df = df.drop('CustomerID',axis=1)

    #-Column Names Standardization
    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.replace(' ','_')

    #-Make Directory
    os.makedirs(os.path.dirname(output_path),exist_ok = True)

    #-Save Cleaned Data
    df.to_csv(output_path,index=False)

    print(f'✅Data Cleaned And Saved at: {output_path}')
    return df