from constant import GLOBALS
from typing import Any
import pickle

def load_encoders_scalers() -> dict[str,Any]:
    """ 
    Load scalers and encoders from pickle file.
    
    Files were s aved at the time of feature engineering and 
    dataset division

    Args:
        None(): None

    Returns:
        Dict: having encoders and scalers.

    Example:{"label_geo_encoder": label_geo_encoder,
                "label_gender_encoder": label_gender_encoder,
                "model_scalers": model_scalers
                }
     """
    with open(GLOBALS["label_encoder_path"], "rb") as file:
        label_encoder = pickle.load(file=file)
    
    with open(GLOBALS["heart_scaler_path"], "rb") as file:
        heart_scaler = pickle.load(file=file)

    return {"label_encoder": label_encoder,
            "heart_scaler": heart_scaler
            }
