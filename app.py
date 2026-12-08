
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

from yfinance import Search
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart AI Trading Dashboard",
    page_icon="📈",
    layout="wide"
)


# ==========================================
# INR FORMAT FUNCTION
# ==========================================

def format_inr(value):

    if value is None:
        return "N/A"

    try:
        value = float(value)

        if not np.isfinite(value):
            return "N/A"

        if value >= 1e7:
            return f"₹ {value / 1e7:.2f} Crore"

        elif value >= 1e5:
            return f"₹ {value / 1e5:.2f} Lakh"

        else:
            return f"₹ {value:,.2f}"

    except (ValueError, TypeError):
        return "N/A"


# ==========================================
# FEATURE ENGINEERING FUNCTION
# ==========================================

def create_features(data):

    df = data[['Close']].copy()

    df['Return'] = df['Close'].pct_change()

    df['MA10'] = df['Close'].rolling(10).mean()

    df['MA50'] = df['Close'].rolling(50).mean()

    df['Volatility'] = df['Return'].rolling(10).std()

    return df


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
    color: white;
}

.main-title {
    font-size: 48px !important;
    font-weight: 900;
    text-align: center;
}

.search-box {
    background-color: #1B4F72;
    padding: 20px;
    border-radius: 15px;
}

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

input {
    background-color: #D6EAF8 !important;
    color: black !important;
}

.metric-box {
    background-color: #154360;
    padding: 20px;
    border-radius: 15px;
    font-size: 22px;
    text-align: center;
}

.info-box {
    background-color: #1F618D;
    padding: 25px;
    border-radius: 15px;
    font-size: 20px;
}

.buy-box {
    background-color: #145A32;
    padding: 25px;
    border-radius: 15px;
    font-size: 24px;
    text-align: center;
}

.sell-box {
    background-color: #78281F;
    padding: 25px;
    border-radius: 15px;
    font-size: 24px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# TITLE
# ==========================================

st.markdown(
    '<p class="main-title">📈 Smart AI Trading Dashboard</p>',
    unsafe_allow_html=True
)

st.markdown(
    "### Analyze global stocks using financial data and Machine Learning"
)


# ==========================================
# STOCK SEARCH
# ==========================================

st.markdown('<div class="search-box">', unsafe_allow_html=True)

st.subheader("🔎 Search Any Stock")

search_query = st.text_input("Enter Company Name")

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

                if st.button(
                    f"{name} ({symbol}) - {exchange}",
                    key=f"stock_{symbol}"
                ):

                    st.session_state["symbol"] = symbol
                    st.session_state["analyze_stock"] = False
                    st.rerun()

        else:

            st.warning("No matching stocks found.")

    except Exception as e:

        st.error(f"Search failed: {e}")

st.markdown('</div>', unsafe_allow_html=True)


# ==========================================
# SELECTED STOCK
# ==========================================

selected_symbol = st.session_state.get("symbol")

if selected_symbol:

    st.success(f"Selected Stock: {selected_symbol}")

    if st.button("🚀 Analyze Selected Stock"):

        st.session_state["analyze_stock"] = True

    if st.session_state.get("analyze_stock", False):

        try:

            with st.spinner("Fetching stock data and analyzing..."):

                stock = yf.Ticker(selected_symbol)

                data = stock.history(period="5y")

                info = stock.info

            if data.empty:

                st.error("Unable to fetch stock data.")
                st.stop()

            if len(data) < 100:

                st.error("Insufficient historical data for reliable analysis.")
                st.stop()

            data = data.dropna(subset=['Close'])

            # ==========================================
            # TOP FINANCIAL METRICS
            # ==========================================

            st.markdown("---")

            st.subheader("📊 Financial Overview")

            col1, col2, col3, col4 = st.columns(4)

            col1.markdown(f"""
            <div class="metric-box">
            💰 Current Price<br><br>
            {format_inr(info.get("currentPrice"))}
            </div>
            """, unsafe_allow_html=True)

            col2.markdown(f"""
            <div class="metric-box">
            🏦 Market Cap<br><br>
            {format_inr(info.get("marketCap"))}
            </div>
            """, unsafe_allow_html=True)

            col3.markdown(f"""
            <div class="metric-box">
            📈 52W High<br><br>
            {format_inr(info.get("fiftyTwoWeekHigh"))}
            </div>
            """, unsafe_allow_html=True)

            col4.markdown(f"""
            <div class="metric-box">
            📉 52W Low<br><br>
            {format_inr(info.get("fiftyTwoWeekLow"))}
            </div>
            """, unsafe_allow_html=True)


            # ==========================================
            # COMPANY INFORMATION
            # ==========================================

            st.markdown("---")

            st.subheader("🏢 Company Financial Details")

            colA, colB = st.columns(2)

            colA.write(
                f"**P/E Ratio:** {info.get('trailingPE', 'N/A')}"
            )

            colA.write(
                f"**Dividend Yield:** {info.get('dividendYield', 'N/A')}"
            )

            colA.write(
                f"**Beta:** {info.get('beta', 'N/A')}"
            )

            colB.write(
                f"**Sector:** {info.get('sector', 'N/A')}"
            )

            colB.write(
                f"**Industry:** {info.get('industry', 'N/A')}"
            )

            colB.write(
                f"**Website:** {info.get('website', 'N/A')}"
            )


            # ==========================================
            # HISTORICAL PRICE CHART
            # ==========================================

            st.markdown("---")

            st.subheader("📈 5-Year Closing Price")

            st.line_chart(data['Close'])


            # ==========================================
            # MACHINE LEARNING
            # ==========================================

            st.markdown("---")

            st.header("🤖 Machine Learning Analysis")

            # Create technical indicators
            features_df = create_features(data)

            feature_columns = [
                'Return',
                'MA10',
                'MA50',
                'Volatility'
            ]

            # Latest available feature row
            latest_features = features_df[
                feature_columns
            ].iloc[[-1]]

            # Create next-day target
            next_close = features_df['Close'].shift(-1)

            target = pd.Series(
                np.where(
                    next_close.notna(),
                    (next_close > features_df['Close']).astype(int),
                    np.nan
                ),
                index=features_df.index
            )

            # Combine features and target
            ml_data = features_df[feature_columns].copy()

            ml_data['Target'] = target

            # Remove rows with missing features or target
            ml_data = ml_data.dropna()

            ml_data['Target'] = ml_data['Target'].astype(int)

            if len(ml_data) < 100:

                st.error("Not enough valid observations for model training.")
                st.stop()

            X = ml_data[feature_columns]

            y = ml_data['Target']

            # ==========================================
            # CHRONOLOGICAL TRAIN-TEST SPLIT
            # ==========================================

            split_index = int(len(X) * 0.80)

            X_train = X.iloc[:split_index]

            X_test = X.iloc[split_index:]

            y_train = y.iloc[:split_index]

            y_test = y.iloc[split_index:]

            if y_train.nunique() < 2 or y_test.nunique() < 2:

                st.error(
                    "The training or testing period contains only one "
                    "target class. Model evaluation is not possible."
                )

                st.stop()

            # ==========================================
            # INITIAL MODEL FOR EVALUATION
            # ==========================================

            evaluation_model = RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                min_samples_split=5,
                min_samples_leaf=2,
                n_jobs=-1
            )

            evaluation_model.fit(X_train, y_train)

            test_predictions = evaluation_model.predict(X_test)

            # Evaluation metrics
            accuracy = accuracy_score(
                y_test,
                test_predictions
            )

            precision = precision_score(
                y_test,
                test_predictions,
                zero_division=0
            )

            recall = recall_score(
                y_test,
                test_predictions,
                zero_division=0
            )

            f1 = f1_score(
                y_test,
                test_predictions,
                zero_division=0
            )

            # ==========================================
            # DISPLAY MODEL PERFORMANCE
            # ==========================================

            st.subheader("📊 Model Evaluation")

            st.caption(
                "Performance on the final 20% of historical observations, "
                "which were not used during evaluation-model training."
            )

            m1, m2, m3, m4 = st.columns(4)

            m1.metric("Accuracy", f"{accuracy * 100:.2f}%")

            m2.metric("Precision", f"{precision * 100:.2f}%")

            m3.metric("Recall", f"{recall * 100:.2f}%")

            m4.metric("F1 Score", f"{f1 * 100:.2f}%")


            # ==========================================
            # FINAL MODEL TRAINING
            # ==========================================

            # Train final model using all valid labelled history
            final_model = RandomForestClassifier(
                n_estimators=200,
                random_state=42,
                min_samples_split=5,
                min_samples_leaf=2,
                n_jobs=-1
            )

            final_model.fit(X, y)

            # Latest feature row is not part of labelled training data
            prediction = final_model.predict(
                latest_features
            )[0]

            probabilities = final_model.predict_proba(
                latest_features
            )[0]

            class_index = list(final_model.classes_).index(1)

            confidence = probabilities[class_index] * 100

            # ==========================================
            # TOMORROW PREDICTION
            # ==========================================

            st.markdown("---")

            st.subheader("🔮 Next Trading Day Movement Prediction")

            if prediction == 1:

                st.markdown(f"""
                <div class="buy-box">
                📈 Predicted Movement: HIGHER<br><br>
                🟢 Model Signal: BUY<br><br>
                Class Probability: {confidence:.2f}%
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown(f"""
                <div class="sell-box">
                📉 Predicted Movement: LOWER<br><br>
                🔴 Model Signal: SELL<br><br>
                Class Probability: {confidence:.2f}%
                </div>
                """, unsafe_allow_html=True)

            st.info(
                "The probability shown is the model's estimated probability "
                "for the predicted class, not a guarantee of market movement."
            )

            st.warning(
                "Educational project only. This model does not provide "
                "personalized investment advice. Stock prices are uncertain, "
                "and past data cannot guarantee future performance."
            )

        except Exception as e:

            st.error(f"An error occurred during analysis: {e}")

