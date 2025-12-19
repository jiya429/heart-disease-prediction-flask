from flask import request,jsonify
from apis import controller,validation
from run import app

@app.route('/predict',methods=['POST'])
def predict():
    data=request.get_json()
    is_valid=validation.predict_validation(data)
    if is_valid == True:
            prediction= controller.predict(data=data)
            return jsonify({"prediction":prediction})
    else:
           
            return is_valid