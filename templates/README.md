# AI Malicious URL Scanner (Advanced Version)

## Project Description

AI Malicious URL Scanner is a cybersecurity-focused web application that detects whether a given URL is safe or potentially malicious.

This system combines Machine Learning prediction with additional security checks to calculate a risk score and classify the URL as SAFE, MEDIUM RISK, or HIGH RISK.

The goal of this project is to demonstrate the practical use of Artificial Intelligence in cybersecurity.

---

## Features

- Machine Learning-based phishing detection
- Risk score calculation (0–100)
- Suspicious keyword detection
- HTTPS validation
- Numeric pattern detection
- Real-time web interface using Flask

---

## Tech Stack

- Python
- Flask
- Scikit-learn
- Pandas
- HTML / CSS

---

## Project Structure

AI-Malicious-URL-Scanner-Advanced-Version/

- train.py
- app.py
- model.pkl
- vectorizer.pkl
- requirements.txt
- templates/
  - index.html

---

## How It Works

1. The system is trained using labeled URLs.
2. When a user enters a URL:
   - The ML model predicts phishing probability.
   - The system checks for suspicious keywords.
   - Verifies HTTPS usage.
   - Detects numeric patterns in the URL.
3. A combined risk score is calculated.
4. The final result is displayed:
   - SAFE
   - MEDIUM RISK
   - HIGH RISK

---

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Train the model:

python train.py

3. Run the application:

python app.py

4. Open in browser:

http://127.0.0.1:5000

---

## Example

Input:
http://secure-bank-login-alert.com

Output:
HIGH RISK
Risk Score: 80/100

Input:
https://github.com

Output:
SAFE
Risk Score: 10/100

---

## Future Improvements

- Domain age verification (WHOIS lookup)
- IP reputation checking
- Integration with VirusTotal API
- REST API version
- Cloud deployment
- Advanced dashboard UI

---

## Author

Rakesh V  
Computer Science Student  
Interested in AI, Cybersecurity, and Data Science
