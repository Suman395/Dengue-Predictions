# Dengue Predictions

This repository contains a simple Flask web application that predicts dengue infection using a pre-trained machine learning model.

## Project Structure

- `dengue-prediction.py` - Flask application serving a prediction API and homepage.
- `models/best_dengue_model.pkl` - Trained dengue prediction model loaded by the app.
- `templates/index.html` - Frontend homepage template for the Flask app.
- `Notebook/dengu.ipynb` - Jupyter notebook for model exploration or development.

## Features

- Loads a trained model with `joblib`
- Exposes a homepage at `/`
- Exposes a prediction endpoint at `/predict`
- Accepts JSON POST input for dengue-related features
- Returns a JSON response with `has_dengue` set to `0` or `1`

## Expected Input for `/predict`

```json
{
  "temperature": 30.5,
  "humidity": 80,
  "precipitation": 12.0,
  "ndvi": 0.45,
  "season": 2,
  "age": 24,
  "gender": 1,
  "location": 3,
  "fever_duration": 4,
  "platelet_count": 120000,
  "wbc_count": 5200,
  "hematocrit": 42.5,
  "rash": 0,
  "bleeding": 0
}
```

## Installation

1. Create a Python virtual environment:

```bash
python -m venv venv
```

2. Activate the virtual environment:

```bash
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install flask joblib numpy
```

## Run the app

```bash
python dengue-prediction.py
```

Then open `http://localhost:5000/` in your browser.

## Notes

- Ensure `models/best_dengue_model.pkl` exists before running the app.
- Update `templates/index.html` if you want a custom homepage.
- This repo currently uses Flask in debug mode; disable debug mode for production.
