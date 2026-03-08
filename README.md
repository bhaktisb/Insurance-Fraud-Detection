# Insurance Fraud Detection

This is a machine learning-based web application built with Flask that predicts whether an auto insurance claim is fraudulent or legitimate. 

<div align="center">
  <img src="https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=1000&auto=format&fit=crop" alt="Dashboard Screenshot Placeholder" width="600px"/>
  <br/>
  <i>(Replace this image with a screenshot of your actual application)</i>
</div>

## Overview
The application takes various details about an incident and the claimant (such as auto details, incident severity, total claim amount, etc.) through a web-based form and utilizes a pre-trained model to classify the claim as Fraudulent or Legitimate.

## Technologies Used
* **Python**: Core programming language.
* **Flask**: Web framework used to serve the application and handle routing.
* **Scikit-Learn / Pickle**: Used to train (offline) and load (`fraud_model.pkl`) the machine learning classification model.
* **NumPy**: Used for feature array manipulation.
* **HTML/CSS**: Frontend user interface (`templates/index.html`).

## Features Evaluated
The model evaluates the following 13 features to make a prediction:
1. Customer Birth Year
2. Insured Zip Code
3. Auto Make
4. Auto Model
5. Auto Year
6. Incident Type
7. Collision Type
8. Incident Severity
9. Incident State
10. Incident City
11. Incident Location
12. Total Claim Amount
13. Days to Claim

## How to Run

1. **Clone or Download** this repository/folder to your local machine.
2. **Install Dependencies**: Make sure you have Python installed. You will need the following libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Application**: Navigate to the directory containing `app.py` and run:
   ```bash
   python app.py
   ```
4. **Access the Web App**: Open your web browser and go to `http://127.0.0.1:5000`. You will see the form to enter claim details and get predictions.

## Project Structure
* `app.py`: The main Flask application script.
* `fraud_model.pkl`: The trained predictive model.
* `requirements.txt`: List of Python dependencies.
* `templates/index.html`: The frontend form for user input.
* `Dataset/`: Contains the datasets used (if applicable) for training the model.
