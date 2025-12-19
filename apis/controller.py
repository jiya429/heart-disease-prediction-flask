from flask import jsonify, make_response
import pandas as pd
import time
from constant import GLOBALS
from run import model,label_encoder,heart_scaler


def predict(data:dict)->dict:
        
    new_data = {
        "Sex": data.get("Sex"),
        "ChestPainType": data.get("ChestPainType"),
        "RestingBP": data.get("RestingBP"),
        "Cholesterol": data.get("Cholesterol"),
        "FastingBS": data.get("FastingBS"),
        "RestingECG": data.get("RestingECG"),
        "MaxHR": data.get("MaxHR"),
        "ExerciseAngina": data.get("ExerciseAngina"),
        "Oldpeak": data.get("Oldpeak"),
        "ST_Slope": data.get("ST_Slope")
    }
    #converting sample data to dataframe
    df = pd.DataFrame([new_data])
    categorical_data=["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"]

    #encoding categorical data
    output = label_encoder.transform(df[categorical_data])

    #converting encoded data to dataframe
    names=label_encoder.get_feature_names_out() 
    encoder_df = pd.DataFrame(output.toarray(), columns=names)

    #concatenating encoded data to dataframe
    df = pd.concat([df, encoder_df], axis=1)

    #dropping categorical data
    df = df.drop(categorical_data, axis=1)
    
    #scaling data
    df = heart_scaler.transform(df)

    start_time = time.time()
    #predicting
    prediction = model.predict(df)
    end_time = time.time()

    time_taken = (end_time - start_time)*1000
    
    converted_prediction=round(prediction[0][0]*100)

    if converted_prediction > 80:
        return f"there is a {converted_prediction}% chance of heart disease and person may soon no more -_- time taken for prediction is {time_taken} milliseconds"
    else:
        return f"there is a {converted_prediction}% chance of heart disease and person is safe #party kro koi dikat nhi# time taken for prediction is {time_taken} milliseconds"