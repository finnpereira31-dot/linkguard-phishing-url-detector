# LinkGuard – Phishing URL Risk Detector

[Live Application](https://finnpereira31-dot.github.io/linkguard-phishing-url-detector/)

## Project Overview

LinkGuard is a machine learning-powered risk assessment application developed by Finn Pereira for Business Intelligence professionals, business analysts, and corporate teams who frequently communicate with stakeholders, clients, and vendors via email.

The application helps users assess suspicious URLs before opening them, supporting proactive risk management, information security, and data-driven decision-making.

## Business Problem

Business Intelligence professionals regularly exchange confidential reports, dashboards, documents, and external links through email.

Phishing links can expose organizations to significant business risks, including:

- Unauthorized access to sensitive business information
- Financial and operational losses
- Data breaches
- Compromised employee credentials
- Disruption of business operations

LinkGuard addresses this challenge by providing an accessible, machine learning-based URL risk assessment tool.

## Key Features

- Real-time phishing risk assessment
- Machine learning-based URL classification
- Phishing risk scoring
- Automated URL feature extraction
- Interactive and responsive web interface
- Browser-based analysis without opening submitted URLs
- Publicly accessible application with no installation required

## Dataset and Model Performance

| Metric | Result |
|---|---:|
| Total labeled URLs | 549,346 |
| Training observations | 439,476 |
| Testing observations | 109,870 |
| Test accuracy | 75.87% |
| Phishing precision | 60.97% |
| Phishing recall | 42.37% |
| Phishing F1-score | 50.00% |

The model uses logistic regression with a stratified 80:20 train-test split and a classification threshold of 0.30.

## Feature Engineering

The machine learning model evaluates seven URL characteristics:

1. URL length
2. Number of periods
3. Presence of suspicious keywords
4. Number of forward slashes
5. Presence of the @ symbol
6. Number of numerical digits
7. Presence of an IP-like address pattern

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Data Analytics | Pandas, NumPy |
| Machine Learning | Scikit-learn, Logistic Regression |
| Frontend Development | HTML, CSS, JavaScript |
| Model Storage | JSON |
| Version Control | GitHub |
| Deployment | GitHub Pages |

## Project Workflow

Dataset Collection → Data Preprocessing → Feature Engineering → Model Training → Performance Evaluation → Application Development → Public Deployment

## Business Value

LinkGuard demonstrates how predictive analytics and machine learning can address real-world business challenges beyond traditional reporting and dashboards.

Key business applications include:

- Operational risk management
- Business intelligence and decision support
- Predictive risk analytics
- Employee security awareness
- Protection of sensitive business information
- Data-driven risk assessment

## Repository Structure

- index.html — Website interface and prediction logic
- model.json — Trained machine learning model parameters
- train_model.py — Model training and performance evaluation
- requirements.txt — Python dependencies
- README.md — Project documentation

## Future Enhancements

- Improved phishing detection recall
- Advanced URL feature engineering
- Additional machine learning models
- Integration with live threat intelligence
- Email security integration
- Historical risk analytics dashboard

## Limitations

LinkGuard is an educational risk assessment application and is not a replacement for enterprise cybersecurity solutions. A low risk score does not guarantee that a URL is safe. The current model has limited phishing recall and does not inspect website content or live domain reputation.

## Developer

**Finn Pereira**

Business Analyst | MS in Business Analytics at Virginia Tech

Business Intelligence • Business Analytics • Predictive Analytics • Machine Learning

[GitHub Profile](https://github.com/finnpereira31-dot)
