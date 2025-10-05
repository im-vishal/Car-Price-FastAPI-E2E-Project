import joblib
import pandas as pd
from sklearn.pipeline import Pipeline
from typing import cast

from app.core.config import settings
from app.cache.redis_cache import set_cached_prediction, get_cached_prediction

model = cast(Pipeline, joblib.load(settings.MODEL_PATH))


def predict_car_price(data: dict):
    cache_key: str = " ".join([str(val) for val in data.values()])
    cached = get_cached_prediction(cache_key)
    if cached:
        return cached
    
    input_data: pd.DataFrame = pd.DataFrame([data])
    prediction: dict = cast(dict, model.predict(input_data)[0])
    set_cached_prediction(cache_key, prediction)
    return prediction