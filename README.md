# 📈 Smart AI Trading Dashboard

### An ML-Powered Stock Market Analysis and Prediction Dashboard

## 📌 Project Overview

Smart AI Trading Dashboard is an interactive stock market analysis application developed using Python and Streamlit.

The application allows users to search for global stocks, explore company financial information, visualize historical stock prices, and generate machine learning-based predictions about the next trading day's market direction.

It uses historical stock market data and a Random Forest Classifier to analyze stock price movements and estimate whether the next closing price may increase or decrease.

The main objective of this project is to combine financial data analysis, machine learning, and interactive visualization into a single dashboard.

## 🎯 Problem Statement

Understanding stock market movements requires analyzing historical prices, financial information, and market trends.

Manually collecting and analyzing this information can be time-consuming.

This project provides an interactive platform where users can explore stock market information, analyze historical price movements, and view machine learning-based market direction predictions.

## ✨ Key Features

- 🔍 **Global Stock Search:** Search for stocks using company names or ticker symbols.
- 💰 **Financial Overview:** Explore important company financial metrics.
- 📊 **Historical Price Visualization:** Analyze up to five years of historical stock prices.
- 🤖 **Machine Learning Predictions:** Predict whether the next trading day's closing price may increase or decrease using Random Forest.
- 📈 **Model Evaluation:** View Accuracy, Precision, Recall, and F1 Score.
- 📉 **Volatility Analysis:** Analyze historical stock price volatility.
- 🇮🇳 **INR Formatting:** Display financial values in Indian Rupees where applicable.
- 🌐 **Interactive Dashboard:** Explore stock information through a user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web dashboard |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| yfinance | Stock market data collection |
| Scikit-learn | Machine learning and model evaluation |
| Random Forest Classifier | Market direction prediction |

## 📂 Data Source

The application uses the `yfinance` Python library to retrieve historical stock market data and company information from Yahoo Finance.

The dashboard fetches approximately five years of historical stock data for the selected company.

## ⚙️ Machine Learning Workflow

### 1. Data Collection

- Retrieve historical stock market data.
- Extract daily closing prices.
- Prepare the collected data for analysis and machine learning.

### 2. Feature Engineering

The following features are generated using historical stock prices:

| Feature | Description |
|---|---|
| Return | Daily percentage change in closing price |
| MA10 | 10-day moving average of closing prices |
| MA50 | 50-day moving average of closing prices |
| Volatility | 10-day rolling standard deviation of daily returns |

### 3. Target Variable Creation

The model predicts the direction of the next trading day's closing price.

- `1` – Next closing price is higher than the current closing price.
- `0` – Next closing price is lower than or equal to the current closing price.

The final historical row, which has no known next-day closing price, is excluded from model training.

### 4. Model Training

A Random Forest Classifier is used for market direction classification.

The training process includes:

1. Preparing the features and target variable.
2. Removing rows with missing feature or target values.
3. Splitting the data chronologically into 80% training data and 20% testing data.
4. Training the Random Forest Classifier on historical training data.
5. Evaluating model performance on unseen test data.
6. Retraining the final model using all valid labelled historical data.
7. Generating the latest market direction prediction.

### 5. Model Evaluation

The dashboard displays four classification evaluation metrics:

| Metric | Description |
|---|---|
| Accuracy | Measures the overall percentage of correct predictions |
| Precision | Measures how many predicted positive cases were actually positive |
| Recall | Measures how many actual positive cases were correctly identified |
| F1 Score | Provides a balance between Precision and Recall |

These metrics are calculated using the chronological test dataset.

*Evaluation results vary depending on the selected stock and available historical data.*

## 📊 Application Features

The dashboard provides the following information:

1. Stock search and selection.
2. Company financial overview.
3. Historical stock price chart.
4. Machine learning-based market direction prediction.
5. Model evaluation metrics.
6. Historical volatility information.

## 🚀 Installation and Setup

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/rudrajpatel1802/Smart-AI-Trading-Dashboard.git
```

### 2. Navigate to the Project Directory

```bash
cd Smart-AI-Trading-Dashboard
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## 📁 Project Structure

```text
Smart-AI-Trading-Dashboard/
│
├── app.py
├── requirements.txt
└── README.md
```

## 🔮 Future Improvements

- Incorporate additional technical indicators.
- Experiment with different machine learning algorithms.
- Implement time-series forecasting techniques.
- Add more advanced stock market analysis tools.
- Improve model evaluation using walk-forward validation.
- Explore additional financial data and market indicators.

## ⚠️ Disclaimer

This project is developed for educational and learning purposes only.

Machine learning predictions are experimental and should not be considered financial or investment advice.

Stock market movements are influenced by several factors, and the model does not guarantee accurate predictions or profits. Always conduct independent research before making financial decisions.

## 👨‍💻 Author

**Rudra Patel**

- GitHub Profile: [rudrajpatel1802](https://github.com/rudrajpatel1802)
- Project Repository: [Smart AI Trading Dashboard](https://github.com/rudrajpatel1802/Smart-AI-Trading-Dashboard)

---

⭐ If you find this project interesting, consider giving the repository a star!
