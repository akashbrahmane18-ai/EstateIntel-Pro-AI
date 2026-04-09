from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load the trained model
model = pickle.load(open('house_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # 1. Get data from the HTML form
    # The order must match: Income, Age, Rooms, Bedrooms, Population
    features = [float(x) for x in request.form.values()]
    
    # 2. Convert to DataFrame (to avoid that UserWarning we saw!)
    feature_names = ['Avg. Area Income', 'Avg. Area House Age', 'Avg. Area Number of Rooms',
                     'Avg. Area Number of Bedrooms', 'Area Population']
    final_features = pd.DataFrame([features], columns=feature_names)
    
    # 3. Predict
    prediction = model.predict(final_features)
    output = round(prediction[0], 2)

    return render_template('index.html', prediction_text=f'Estimated House Price: ${output:,}')

if __name__ == "__main__":
    app.run(debug=True)