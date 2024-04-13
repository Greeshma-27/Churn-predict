from flask import Flask, request, jsonify
import numpy as np
import pickle

model = pickle.load(open('model.pkl', 'rb'))

app = Flask(__name__)

@app.route('/')
def index():
    return "Hello world"

@app.route('/predict', methods=['POST'])
def predict():
    Al = float(request.form.get('Al'))
    Total_day_minutes = float(request.form.get('Total_day_minutes'))
    Total_day_calls = float(request.form.get('Total_day_calls'))
    Total_day_charge = float(request.form.get('Total_day_charge'))
    Total_night_minutes = float(request.form.get('Total_night_minutes'))
    Total_night_calls = float(request.form.get('Total_night_calls'))
    Total_night_charge = float(request.form.get('Total_night_charge'))
    Customer_service_calls = float(request.form.get('Customer_service_calls'))
    
    input_query = np.array([[Al, Total_day_minutes, Total_day_calls, Total_day_charge, Total_night_minutes, Total_night_calls, Total_night_charge, Customer_service_calls]])

    result = model.predict(input_query)[0]

    return jsonify({'Churn': str(result)})

if __name__ == '__main__':
    app.run(debug=True)


