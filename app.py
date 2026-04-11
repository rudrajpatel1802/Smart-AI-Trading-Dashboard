# ==========================================
# 🌍 Smart AI Trading Dashboard
# Global Search + INR Format + Prediction
# ==========================================

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from yfinance import Search

st.set_page_config(page_title="Smart Trading Dashboard", layout="wide")

# ---------- INR FORMAT FUNCTION ----------
def format_inr(value):
    if value is None:
        return "N/A"
    try:
        value = float(value)
        if value >= 1e7:
            return f"₹ {value/1e7:.2f} Crore"
        elif value >= 1e5:
            return f"₹ {value/1e5:.2f} Lakh"
        else:
            return f"₹ {value:,.2f}"
    except:
        return value

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
    color: white;
}

.main-title {
    font-size:48px !important;
    font-weight:900;
    text-align:center;
}

/* Search Box */
.search-box {
    background-color:#1B4F72;
    padding:20px;
    border-radius:15px;
}

/* Fix Buttons */
div.stButton > button {
    background-color: #1B4F72;
    color: white;
    font-weight: 600;
    border-radius: 10px;
    padding: 10px;
    border: none;
}

div.stButton > button:hover {
    background-color: #21618C;
    color: white;
}

/* Fix Text Input */
input {
    background-color: #D6EAF8 !important;
    color: black !important;
}

/* Metric Cards */
.metric-box {
    background-color:#154360;
    padding:20px;
    border-radius:15px;
    font-size:22px;
    text-align:center;
}

.info-box {
    background-color:#1F618D;
    padding:25px;
    border-radius:15px;
    font-size:20px;
}

.buy-box {
    background-color:#145A32;
    padding:25px;
    border-radius:15px;
    font-size:24px;
    text-align:center;
}

.sell-box {
    background-color:#78281F;
    padding:25px;
    border-radius:15px;
    font-size:24px;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown('<p class="main-title">📈 Smart AI Trading Dashboard</p>', unsafe_allow_html=True)

# ---------- SEARCH SECTION ----------
st.markdown('<div class="search-box">', unsafe_allow_html=True)
st.subheader("🔎 Search Any Stock")

search_query = st.text_input("Enter Company Name")

selected_symbol = None

if search_query:
    try:
        search = Search(search_query)
        results = search.quotes

        if results:
            st.markdown("### 🔍 Search Results")

            for item in results[:10]:
                symbol = item.get("symbol", "")
                name = item.get("shortname", "N/A")
                exchange = item.get("exchange", "")

                if st.button(f"{name} ({symbol}) - {exchange}"):
                    st.session_state["symbol"] = symbol
        else:
            st.warning("No matching stocks found.")
    except:
        st.error("Search failed. Try another name.")

st.markdown('</div>', unsafe_allow_html=True)

# Keep selected stock
if "symbol" in st.session_state:
    selected_symbol = st.session_state["symbol"]

analyze = st.button("🚀 Analyze Selected Stock")

# ---------- ANALYSIS ----------
if analyze and selected_symbol:

    stock = yf.Ticker(selected_symbol)
    data = stock.history(period="5y")

    if data.empty:
        st.error("Unable to fetch stock data ❌")
        st.stop()

    info = stock.info

    st.success(f"Showing analysis for: {selected_symbol}")

    # ---------- TOP METRICS ----------
    col1, col2, col3, col4 = st.columns(4)

    col1.markdown(f"""
    <div class="metric-box">
    💰 Current Price <br>
    {format_inr(info.get("currentPrice"))}
    </div>
    """, unsafe_allow_html=True)

    col2.markdown(f"""
    <div class="metric-box">
    🏦 Market Cap <br>
    {format_inr(info.get("marketCap"))}
    </div>
    """, unsafe_allow_html=True)

    col3.markdown(f"""
    <div class="metric-box">
    📈 52W High <br>
    {format_inr(info.get("fiftyTwoWeekHigh"))}
    </div>
    """, unsafe_allow_html=True)

    col4.markdown(f"""
    <div class="metric-box">
    📉 52W Low <br>
    {format_inr(info.get("fiftyTwoWeekLow"))}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ---------- COMPANY INFO ----------
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.subheader("📊 Company Financial Details")

    colA, colB = st.columns(2)

    colA.markdown(f"🔹 **P/E Ratio:** {info.get('trailingPE', 'N/A')}")
    colA.markdown(f"🔹 **Dividend Yield:** {info.get('dividendYield', 'N/A')}")
    colA.markdown(f"🔹 **Beta:** {info.get('beta', 'N/A')}")

    colB.markdown(f"🔹 **Sector:** {info.get('sector', 'N/A')}")
    colB.markdown(f"🔹 **Industry:** {info.get('industry', 'N/A')}")
    colB.markdown(f"🔹 **Website:** {info.get('website', 'N/A')}")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("---")

    # ---------- PRICE CHART ----------
    st.subheader("📊 5-Year Closing Price")
    st.line_chart(data['Close'])

    # ---------- ML PREDICTION ----------
    df = data[['Close']].copy()
    df['Return'] = df['Close'].pct_change()
    df['MA10'] = df['Close'].rolling(10).mean()
    df['MA50'] = df['Close'].rolling(50).mean()
    df['Volatility'] = df['Return'].rolling(10).std()

    df['Target'] = np.where(df['Close'].shift(-1) > df['Close'], 1, 0)
    df = df.dropna()

    X = df[['Return', 'MA10', 'MA50', 'Volatility']]
    y = df['Target']

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X, y)

    latest_data = X.iloc[-1].values.reshape(1, -1)
    prediction = model.predict(latest_data)[0]
    probability = model.predict_proba(latest_data)[0]

    st.markdown("## 🔮 Tomorrow Prediction")

    if prediction == 1:
        st.markdown(f"""
        <div class="buy-box">
        📈 Prediction: HIGHER <br><br>
        🟢 Recommendation: BUY <br><br>
        Confidence: {round(probability[1]*100,2)}%
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="sell-box">
        📉 Prediction: LOWER <br><br>
        🔴 Recommendation: SELL <br><br>
        Confidence: {round(probability[0]*100,2)}%
        </div>
        """, unsafe_allow_html=True)

    st.info("⚠ Educational purpose only. Not financial advice.")