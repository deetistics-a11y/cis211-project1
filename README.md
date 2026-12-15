# CIS 211 Project #1: Learning Portfolio and Event Planner

This Streamlit app is a fictional student learning portfolio and campus-event budget estimator created for CIS 211 Project #1.

## Pages
- **Home:** introduces a fictional Computer Information Systems student and displays skills from a Python list and profile details from a dictionary.
- **Coursework:** **Coursework:** summarizes my completed work from Lab 2 (Bright Bakery Order Calculator) and Lab 4 (Fries Forever Streamlit Project).
- **Event Planner:** estimates refreshment and room costs using the fixed classroom prices and rules in the assignment.

## Run the app
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the supplied calculation tests with:
```sh
python -m unittest -v test_planner.py
```

## Rules and limitations
The classroom prices are fictional. A 10% discount applies to refreshments only at 50 or more attendees. The room fee is flat and is never discounted. The app does not book events, take payments, authenticate visitors, or save visitor records. It does not require an API key or AI service to run.

## Assistance disclosure
The supplied starter structure and assignment requirements were retained. AI assistance was used to help implement and explain the Python and Streamlit code. The student must review the code, perform the required app tests, and complete the private report with actual observations before submission.

## Publication
GitHub repository URL: add after publishing.
Live Streamlit URL: add after deployment.
