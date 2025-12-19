def predict_validation(data: dict):
    
    required_fields = ["Sex","ChestPainType","RestingBP","Cholesterol","FastingBS","RestingECG","MaxHR","ExerciseAngina","Oldpeak","ST_Slope"]

    for field in required_fields:
        if field not in data:
            return {"error": f"Missing field: {field}"}

    return True