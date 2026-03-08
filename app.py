from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("fraud_model.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():
    try:

        features = [
            float(request.form['customer_birth_year']),
            float(request.form['insured_zip']),
            float(request.form['auto_make']),
            float(request.form['auto_model']),
            float(request.form['auto_year']),
            float(request.form['incident_type']),
            float(request.form['collision_type']),
            float(request.form['incident_severity']),
            float(request.form['incident_state']),
            float(request.form['incident_city']),
            float(request.form['incident_location']),
            float(request.form['total_claim_amount']),
            float(request.form['days_to_claim'])
        ]

        final_features = np.array(features).reshape(1, -1)

        prediction = model.predict(final_features)

        if prediction[0] == 1:
            output = "Prediction Result: Fraudulent Claim"
        else:
            output = "Prediction Result: Legitimate Claim"

        return render_template("index.html", prediction_text=output)

    except Exception as e:
        print(e)
        return render_template("index.html",
                               prediction_text="Error: Please enter valid numeric values for all fields.")


if __name__ == "__main__":
    app.run(debug=True)