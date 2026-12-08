# 📈 Smart AI Trading Dashboard

### An ML-Powered Stock Market Analysis and Prediction Dashboard

📌 Project Overview
Smart AI Trading Dashboard is an interactive stock market analysis application developed using Python and Streamlit.

The application allows users to search for global stocks, explore company financial information, visualize historical stock prices, and generate machine learning-based predictions about the next trading day's market direction.

It uses historical stock market data and a Random Forest Classifier to analyze price movements and estimate whether a stock's next closing price may increase or decrease.
🎯 Problem Statement
Understanding stock market movements requires analyzing historical prices, financial information, and market trends.

This project brings stock information, historical data visualization, and machine learning predictions together in one interactive dashboard to make stock analysis easier to explore.
✨ Key Features
- 🔍 Global Stock Search: Search for companies using stock names or ticker symbols.
- 💰 Financial Overview: View important company financial metrics.
- 📊 Historical Price Visualization: Analyze up to five years of stock price history.
- 🤖 AI-Based Market Prediction: Random Forest Classifier predicts the next trading day's price direction.
- 📈 Model Evaluation: Displays Accuracy, Precision, Recall, and F1 Score.
- 📉 Volatility Analysis: Calculates historical price volatility.
- 🇮🇳 INR Formatting: Displays financial values in Indian Rupees where applicable.
- 🌐 Interactive Dashboard: Explore stock information through a Streamlit interface.
🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
Streamlit	Interactive dashboard
Pandas	Data manipulation
NumPy	Numerical operations
yfinance	Historical stock market data
Scikit-learn	Machine learning
Random Forest	Classification model📂 Data Source
The application retrieves historical stock prices and company information using the yfinance Python library, which provides access to Yahoo Finance data.

The dashboard fetches approximately five years of historical stock data for the selected company.
⚙️ Machine Learning Workflow
1. Data Collection
- Retrieve historical stock market data.
- Extract daily closing prices.
- Prepare the data for machine learning.
2. Feature Engineering
The following features are generated from historical stock prices:
Feature	Description
Return	Daily percentage change in closing price
MA10	10-day moving average
MA50	50-day moving average
Volatility	10-day rolling standard deviation of returns3. Target Variable
The target variable identifies the direction of the next trading day's closing price:
- 1 – Next closing price is higher.
- 0 – Next closing price is lower or equal.
The final row, which has no known next-day closing price, is excluded from model training.
4. Model Training
- Random Forest Classifier is used.
- Historical labelled data is divided chronologically.
- 80% of the data is used for training.
- 20% is used for testing.
- The model is evaluated on the test data.
- A final model is trained on all valid labelled historical data to generate the latest prediction.
5. Model Evaluation
The dashboard displays four classification metrics:
Metric	Purpose
Accuracy	Overall correct predictions
Precision	Correct positive predictions among predicted positives
Recall	Positive cases correctly identified
F1 Score	Balance between precision and recallEvaluation results depend on the selected stock and the historical data available.
🖥️ Application Output
The dashboard provides:
1. Stock search and selection.
2. Company financial overview.
3. Historical stock price chart.
4. Machine learning prediction.
5. Model evaluation metrics.
6. Volatility information.
🚀 Installation and Setup
Follow these steps to run the project locally.
1. Clone the Repository
git clone https://github.com/rudrajpatel1802/Smart-AI-Trading-Dashboard.git
2. Navigate to the Project Directory
cd Smart-AI-Trading-Dashboard
3. Install Required Libraries
pip install -r requirements.txt
4. Run the Application
python -m streamlit run app.py
The dashboard will open in your default web browser.
📁 Project Structure
Smart-AI-Trading-Dashboard/
│
├── app.py
├── requirements.txt
└── README.md
🔮 Future Improvements
- Incorporate additional technical indicators.
- Experiment with other machine learning algorithms.
- Add more advanced stock analysis tools.
- Explore time-series forecasting techniques.
- Improve model evaluation using walk-forward validation.
⚠️ Disclaimer
This project is developed for educational and learning purposes only.

Machine learning predictions are experimental and should not be considered financial or investment advice. Stock market movements are influenced by many factors, and the model does not guarantee accurate predictions or profits.
👨‍💻 Author
Rudra Patel
- GitHub: rudrajpatel1802
- Project Repository: Smart AI Trading Dashboard
