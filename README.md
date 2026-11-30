# FraudShieldAI

**AI-assisted cyber fraud and scam-message detection prototype**

FraudShieldAI is a Flask web application that analyzes SMS, WhatsApp and email text for patterns associated with common scams. It returns a Scam/Safe prediction, a predicted fraud category, a confidence score, a risk score, and safety guidance.

> **Important:** This is an educational prototype, not a production fraud-detection service. A "Safe" result is not a guarantee that a message is genuine. Verify requests independently and never share OTPs, PINs or passwords.

## Features

- Scam versus Safe message classification
- Predicted fraud category for messages classified as scams
- Confidence percentage and risk score/level
- Safety advice and emergency response guidance
- Chat-style web interface
- Dashboard counters for the current browser session

## Fraud categories represented in the training data

- OTP Fraud
- Lottery Scam
- Job Scam
- Loan Scam
- KYC Update Scam
- Phishing Link
- Investment Scam

## Technology

- Python 3.12
- Flask
- scikit-learn
- pandas and NumPy
- TF-IDF text features and Logistic Regression classifiers
- HTML, CSS and JavaScript

## Repository layout

```text
.
├── app.py
├── predict.py
├── train_model.py
├── generate_dataset.py
├── requirements.txt
├── .python-version
├── .gitignore
├── model/
│   ├── vectorizer.pkl
│   ├── label_model.pkl
│   └── type_model.pkl
├── data/
│   └── dataset.csv
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Privacy

The public demo processes submitted text in memory to produce a prediction. It does not write submitted message text to an application database, and it does not provide a message-history endpoint. Dashboard counters are maintained in the current browser page only.

Do not submit real OTPs, passwords, PINs, account numbers or private messages. Use fictional test messages only.

## Run locally (Windows)

1. Install 64-bit Python 3.12.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:

   ```cmd
   py -3.12-64 -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```cmd
   python -m pip install -r requirements.txt
   ```

5. Start the Flask development server:

   ```cmd
   python app.py
   ```

6. Visit http://127.0.0.1:5000.

## Deploy on Render

This repository is structured with `app.py` and `requirements.txt` at the root.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Runtime: Python 3.12.10 (also specified in `.python-version`)

## Model and dataset notes

The committed training dataset is synthetic/template-generated demonstration data. Evaluation on this dataset does not establish real-world detection accuracy. The confidence percentage is the model's predicted class probability, not a measured accuracy score.

## Safety

- Treat all predictions as advisory, not definitive.
- A "Safe" result does not prove a message is legitimate.
- Verify unusual requests through an official contact channel.
- The prototype is not a substitute for contacting a bank or the relevant cybercrime authority.
