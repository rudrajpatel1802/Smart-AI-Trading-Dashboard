# 📈 Smart AI Trading Dashboard

## 📌 Overview

Smart AI Trading Dashboard is an interactive web application that allows users to search global stocks, analyze financial data, and predict future price movement using machine learning.

The system provides real-time insights, visualizations, and AI-based predictions to assist in understanding stock market trends.

---

## 🚀 Features

* 🔎 Search any stock globally
* 📊 Real-time financial metrics (Price, Market Cap, 52W High/Low)
* 📈 5-year stock price visualization
* 🏢 Company details (Sector, Industry, P/E Ratio, etc.)
* 🤖 Machine Learning-based prediction (Buy/Sell)
* 📉 Volatility & trend analysis
* 💰 INR currency formatting
* 🎨 Interactive dark-themed UI

---

## 🧠 Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn (Random Forest)
* yFinance API

---

## ⚙ How It Works

1. User searches for a company name
2. System fetches stock data using yFinance
3. Displays:

   * Financial metrics
   * Historical price chart
4. Machine learning model analyzes:

   * Returns
   * Moving averages
   * Volatility
5. Predicts whether next day price will go **UP or DOWN**
6. Shows Buy/Sell recommendation with confidence

---

## ▶️ How to Run

```bash id="8u1hkp"
pip install streamlit yfinance pandas numpy scikit-learn
streamlit run app.py
```

---

## ⚠ Disclaimer

This project is for educational purposes only and should not be used for real financial decisions.

---

## 👨‍💻 Author

Rudra Patel
AIML Engineering Student
