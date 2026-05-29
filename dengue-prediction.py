from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model
model = joblib.load('models/best_dengue_model.pkl')

@app.route('/')
def index():
    # Return a simple welcome message or render an HTML file
    return render_template('index.html')  # If you have an 'index.html' file for your homepage

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from the request
        input_data = request.json

        # Extract features from input_data (the keys should match the frontend keys)
        features = np.array([[
            input_data['temperature'],
            input_data['humidity'],
            input_data['precipitation'],
            input_data['ndvi'],
            input_data['season'],
            input_data['age'],
            input_data['gender'],
            input_data['location'],
            input_data['fever_duration'],
            input_data['platelet_count'],
            input_data['wbc_count'],
            input_data['hematocrit'],
            input_data['rash'],
            input_data['bleeding']
        ]])

        # Predict using the model
        prediction = model.predict(features)

        # Return the prediction result
        return jsonify({'has_dengue': int(prediction[0])})  # 1 or 0 for has_dengue

    except Exception as e:
        # Handle exceptions and send an error response
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
