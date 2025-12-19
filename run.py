from flask import Flask
import os
from keras.models import load_model
from constant import GLOBALS
from methods import load_encoders_scalers

# Load encoders, scalers and model
model=load_model(GLOBALS["model_path"])
encoders = load_encoders_scalers()
label_encoder = encoders["label_encoder"]
heart_scaler = encoders["heart_scaler"]

app=Flask(__name__)

from apis.routes import *
if __name__== "__main__":
    app.run()
    