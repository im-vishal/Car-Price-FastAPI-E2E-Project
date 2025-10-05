from pathlib import Path

DATA_DIR: Path = Path('data')
DATA_FILE_NAME: str = 'car-details.csv'
DATA_FILE_PATH: Path = DATA_DIR / DATA_FILE_NAME

APP_DIR: Path = Path('app')
MODEL_DIR_NAME: Path = Path('models')
MODEL_NAME: str = 'model.joblib'
MODEL_DIR: Path = APP_DIR / MODEL_DIR_NAME
MODEL_PATH: Path = MODEL_DIR / MODEL_NAME