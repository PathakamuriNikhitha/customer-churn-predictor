from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd


app = Flask(__name__)


# Load trained model
model = joblib.load("churn_model.pkl")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction API
@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get JSON data from frontend
        data = request.get_json()

        # Create DataFrame with the same feature names
        customer = pd.DataFrame([{
            "Tenure Months": float(data["tenure"]),
            "Monthly Charges": float(data["monthly"]),
            "Total Charges": float(data["total"]),
            "Contract": data["contract"],
            "Internet Service": data["internet"],
            "Payment Method": data["payment"]
        }])


        # Predict churn
        prediction = model.predict(customer)[0]


        # Get churn probability
        probability = model.predict_proba(customer)[0][1]


        # Convert probability to percentage
        risk_percentage = round(probability * 100, 2)


        # Determine risk level
        if risk_percentage >= 70:
            risk_level = "High"
        elif risk_percentage >= 40:
            risk_level = "Medium"
        else:
            risk_level = "Low"


        # Convert prediction to readable text
        if prediction == 1:
            prediction_text = "Customer is likely to churn"
        else:
            prediction_text = "Customer is unlikely to churn"


        # Send response to frontend
        return jsonify({
            "prediction": prediction_text,
            "probability": risk_percentage,
            "risk": risk_level
        })


    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


# Start application
if __name__ == "__main__":
    app.run(debug=True)