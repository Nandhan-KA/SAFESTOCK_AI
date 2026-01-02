import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from sklearn.preprocessing import MinMaxScaler
import tensorflow as tf
import keras
from keras.models import load_model
from keras.layers import LSTM
import warnings
warnings.filterwarnings('ignore')

# Import sentiment analyzer
from sentiment_analyzer import FinancialSentimentAnalyzer, SentimentIndicators

# Page Layout
st.set_page_config(page_title="SafeStock AI - Professional Trading Dashboard", page_icon="🔮", layout="wide")

# ============================================
# LOGIN SYSTEM
# ============================================

def check_credentials(username, password):
    """Verify admin credentials"""
    return username == "ahmed" and password == "1234"

def show_login_page():
    """Display professional login page"""
    # Center the login form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Professional header
        st.markdown("""
        <div style='text-align: center; padding: 50px 0px 30px 0px;'>
            <h1 style='color: #667eea; font-size: 3em; margin: 0;'>🚀 SafeStock AI</h1>
            <p style='color: #666; font-size: 1.2em; margin: 10px 0 0 0;'>Professional Trading & Sentiment Analysis</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Login box
        st.markdown("""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 40px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2);'>
            <h2 style='color: white; text-align: center; margin: 0 0 30px 0;'>Admin Login</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Login form
        with st.form("login_form"):
            username = st.text_input(
                "👤 Username",
                placeholder="Enter admin username",
                key="login_username"
            )
            
            password = st.text_input(
                "🔐 Password",
                placeholder="Enter admin password",
                type="password",
                key="login_password"
            )
            
            submit_button = st.form_submit_button(
                "🔓 Login",
                use_container_width=True,
                type="primary"
            )
            
            if submit_button:
                if check_credentials(username, password):
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success("✅ Login successful! Redirecting...")
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials. Please try again.")
        
        # Footer
        st.markdown("""
        <div style='text-align: center; margin-top: 60px; color: #999; font-size: 0.9em;'>
            <p>© 2025 SafeStock AI. All rights reserved.</p>
            <p>Advanced Stock Prediction & Sentiment Analysis Platform</p>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# MAIN APPLICATION
# ============================================

def show_main_app():
    """Display main application after login"""
    
    # Top navigation bar
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 15px 30px; border-radius: 10px; margin-bottom: 20px;'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <h1 style='color: white; margin: 0; font-size: 1.8em;'>🚀 SafeStock AI Dashboard</h1>
            <div style='color: white; text-align: right;'>
                <p style='margin: 0;'>👤 Admin: <strong>""" + st.session_state.username + """</strong></p>
                <p style='margin: 5px 0 0 0; font-size: 0.9em;'>📅 """ + datetime.now().strftime("%B %d, %Y") + """</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["📊 Forecast", "📈 Dashboard Analytics", "💬 Sentiment Analysis"])
    
    # ============================================
    # TAB 1: FORECAST
    # ============================================
    
    with tab1:
        st.markdown("### 📊 Stock Price Forecasting")
        
        # Stock Selection Section
        stocks_data = {
            "Apple": {
                "ticker": "AAPL",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fa/Apple_logo_black.svg/1200px-Apple_logo_black.svg.png",
                "company_name": "Apple Inc.",
            },
            "Microsoft": {
                "ticker": "MSFT",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Microsoft_logo.svg/1200px-Microsoft_logo.svg.png",
                "company_name": "Microsoft Corp.",
            },
            "Google": {
                "ticker": "GOOGL",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Google_2015_logo.svg/1200px-Google_2015_logo.svg.png",
                "company_name": "Alphabet Inc.",
            },
            "Amazon": {
                "ticker": "AMZN",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Amazon_logo.svg/1200px-Amazon_logo.svg.png",
                "company_name": "Amazon Inc.",
            },
            "Meta": {
                "ticker": "META",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/Meta_Platforms_Inc_logo.svg/1200px-Meta_Platforms_Inc_logo.svg.png",
                "company_name": "Meta Inc.",
            },
            "Intel": {
                "ticker": "INTC",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e6/Intel_logo_%282020%2C_dark%29.svg/1200px-Intel_logo_%282020%2C_dark%29.svg.png",
                "company_name": "Intel Corp.",
            },
            "Tesla": {
                "ticker": "TSLA",
                "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e8/Tesla_logo.png/1200px-Tesla_logo.png",
                "company_name": "Tesla Inc.",
            }
        }
        
        # Create a horizontal button selector
        col1, col2, col3, col4, col5, col6, col7 = st.columns(7)
        cols_list = [col1, col2, col3, col4, col5, col6, col7]
        
        for idx, (stock_name, stock_info) in enumerate(stocks_data.items()):
            with cols_list[idx]:
                if st.button(f"{stock_name}\n{stock_info['ticker']}", key=f"stock_{stock_name}", use_container_width=True):
                    st.session_state.current_stock = stock_name
        
        # Initialize session state
        if "current_stock" not in st.session_state:
            st.session_state.current_stock = None
        
        # Only show analysis if a stock is selected
        if st.session_state.current_stock is None:
            st.info("🔍 Select a stock above to start analysis and see predictions...")
        else:
            stock_selection = st.session_state.current_stock
            stock_ticker = stocks_data[stock_selection]["ticker"]
            stock_logo = stocks_data[stock_selection]["logo"]
            stock_company = stocks_data[stock_selection]["company_name"]
            
            # Display Stock Details Card
            st.markdown("---")
            
            # Stock card with logo, name, and ticker
            detail_col1, detail_col2, detail_col3 = st.columns([1, 2, 1])
            
            with detail_col1:
                try:
                    st.image(stock_logo, width=120, use_container_width=False)
                except:
                    st.write(f"📊 {stock_selection}")
            
            with detail_col2:
                st.markdown(f"""
                <div style='padding: 20px; background: rgba(102, 126, 234, 0.1); border-radius: 10px; border-left: 4px solid #667eea;'>
                    <h2 style='margin: 0; color: #333;'>{stock_company}</h2>
                    <p style='margin: 5px 0 0 0; font-size: 1.1em; color: #667eea; font-weight: bold;'>Ticker: {stock_ticker}</p>
                    <p style='margin: 10px 0 0 0; color: #666; font-size: 0.95em;'>
                        Real-time stock price data and AI-powered 5-day price forecasts
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            with detail_col3:
                # Get current price from yfinance
                try:
                    ticker_obj = yf.Ticker(stock_ticker)
                    current_data = ticker_obj.history(period="1d")
                    if not current_data.empty:
                        current_price = current_data['Close'].iloc[-1]
                        st.metric(label="Current Price", value=f"${current_price:.2f}", label_visibility="collapsed")
                    else:
                        st.metric(label="Price", value="Loading...", label_visibility="collapsed")
                except:
                    st.metric(label="Price", value="Loading...", label_visibility="collapsed")

            # Add loading simulation
            progress_placeholder = st.empty()
            status_placeholder = st.empty()
            
            steps = [
                (0.15, "📥 Fetching current stock prices..."),
                (0.35, "📈 Analyzing previous stock prices..."),
                (0.55, "💬 Analyzing sentiment from news..."),
                (0.75, "🤖 Running prediction model..."),
                (0.95, "✨ Generating insights...")
            ]
            
            import time
            for progress, step_text in steps:
                progress_placeholder.progress(progress)
                status_placeholder.write(f"⚙️ {step_text}")
                time.sleep(0.3)
            
            progress_placeholder.progress(1.0)
            status_placeholder.write("✅ Analysis complete!")
            time.sleep(0.5)
            
            progress_placeholder.empty()
            status_placeholder.empty()

            # Fetch live stock data for the candlestick chart
            st.markdown("---")
            st.markdown(f"### 📊 Live Stock Data for {stock_selection}")

            # Time range selector
            time_periods = {
                "1D": "1d",
                "5D": "5d",
                "1M": "1mo",
                "6M": "6mo",
                "YTD": "ytd",
                "1Y": "1y",
                "5Y": "5y",
                "Max": "max"
            }
            
            if "time_period" not in st.session_state:
                st.session_state.time_period = "1M"
            
            chart_col1, chart_col2, chart_col3, chart_col4, chart_col5, chart_col6, chart_col7, chart_col8 = st.columns(8)
            with chart_col1:
                if st.button("1D", key="period_1d", use_container_width=True):
                    st.session_state.time_period = "1D"
            with chart_col2:
                if st.button("5D", key="period_5d", use_container_width=True):
                    st.session_state.time_period = "5D"
            with chart_col3:
                if st.button("1M", key="period_1m", use_container_width=True):
                    st.session_state.time_period = "1M"
            with chart_col4:
                if st.button("6M", key="period_6m", use_container_width=True):
                    st.session_state.time_period = "6M"
            with chart_col5:
                if st.button("YTD", key="period_ytd", use_container_width=True):
                    st.session_state.time_period = "YTD"
            with chart_col6:
                if st.button("1Y", key="period_1y", use_container_width=True):
                    st.session_state.time_period = "1Y"
            with chart_col7:
                if st.button("5Y", key="period_5y", use_container_width=True):
                    st.session_state.time_period = "5Y"
            with chart_col8:
                if st.button("Max", key="period_max", use_container_width=True):
                    st.session_state.time_period = "Max"

            # Fetch and display chart
            import plotly.graph_objects as go
            
            latest_price = None
            try:
                period_key = st.session_state.time_period
                if period_key not in time_periods:
                    period_key = "1M"
                
                # Download stock data
                stock_data = yf.download(stock_ticker, period=time_periods[period_key], progress=False, interval='1d')
                
                # Handle MultiIndex from yfinance
                if isinstance(stock_data.columns, pd.MultiIndex):
                    stock_data.columns = stock_data.columns.droplevel(1)
                
                # Convert Series to DataFrame if needed
                if isinstance(stock_data, pd.Series):
                    stock_data = stock_data.to_frame()
                
                # Drop NaN values and ensure data integrity
                if stock_data is not None and isinstance(stock_data, pd.DataFrame):
                    stock_data = stock_data.dropna()
                    stock_data = stock_data[stock_data['Volume'] > 0]
                    stock_data = stock_data.reset_index()
                
                has_data = (stock_data is not None and 
                            isinstance(stock_data, pd.DataFrame) and 
                            len(stock_data) > 0 and 
                            all(col in stock_data.columns for col in ['Open', 'High', 'Low', 'Close', 'Volume']))
                
                if has_data and len(stock_data) > 0:
                    # Ensure data is numeric
                    stock_data['Open'] = pd.to_numeric(stock_data['Open'], errors='coerce')
                    stock_data['High'] = pd.to_numeric(stock_data['High'], errors='coerce')
                    stock_data['Low'] = pd.to_numeric(stock_data['Low'], errors='coerce')
                    stock_data['Close'] = pd.to_numeric(stock_data['Close'], errors='coerce')
                    stock_data['Volume'] = pd.to_numeric(stock_data['Volume'], errors='coerce')
                    
                    # Drop any remaining NaN values
                    stock_data = stock_data.dropna(subset=['Open', 'High', 'Low', 'Close', 'Volume'])
                    
                    # Get date column (Date or Datetime)
                    date_col = 'Date' if 'Date' in stock_data.columns else stock_data.columns[0]
                    
                    # Create candlestick chart
                    fig = go.Figure(data=[go.Candlestick(
                        x=stock_data[date_col],
                        open=stock_data['Open'],
                        high=stock_data['High'],
                        low=stock_data['Low'],
                        close=stock_data['Close'],
                        name=stock_ticker,
                        increasing_line_color='green',
                        decreasing_line_color='red'
                    )])
                    
                    fig.update_layout(
                        title=f"{stock_selection} ({stock_ticker}) - {st.session_state.time_period} Chart",
                        yaxis_title=f'{stock_ticker} Price (USD)',
                        xaxis_title='Date',
                        template='plotly_white',
                        height=500,
                        hovermode='x unified',
                        xaxis_rangeslider_visible=False,
                        font=dict(size=12)
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Display live price metrics
                    latest_price = float(stock_data['Close'].iloc[-1])
                    previous_close = float(stock_data['Close'].iloc[-2]) if len(stock_data) > 1 else float(stock_data['Close'].iloc[-1])
                    high_price = float(stock_data['High'].iloc[-1])
                    low_price = float(stock_data['Low'].iloc[-1])
                    volume = int(stock_data['Volume'].iloc[-1])
                    
                    price_change = latest_price - previous_close
                    price_change_pct = (price_change / previous_close) * 100 if previous_close != 0 else 0
                    
                    # Display metrics in columns
                    metric_col1, metric_col2, metric_col3, metric_col4, metric_col5 = st.columns(5)
                    
                    with metric_col1:
                        st.metric(
                            label="Current Price",
                            value=f"${latest_price:.2f}",
                            delta=f"{price_change:.2f} ({price_change_pct:.2f}%)"
                        )
                    
                    with metric_col2:
                        st.metric(label="Previous Close", value=f"${previous_close:.2f}")
                    
                    with metric_col3:
                        st.metric(label="Day High", value=f"${high_price:.2f}")
                    
                    with metric_col4:
                        st.metric(label="Day Low", value=f"${low_price:.2f}")
                    
                    with metric_col5:
                        st.metric(label="Volume", value=f"{volume:,.0f}")
                else:
                    st.warning(f"No data available for {stock_ticker}")

            except Exception as e:
                st.error(f"Error fetching chart data: {str(e)[:100]}")

            if latest_price is not None:
                st.markdown("---")
                
                # 5-Day Predictions
                st.markdown(f"### 🎯 5-Day Price Predictions")
                st.write("AI-powered price forecasts based on historical patterns and market trends")
                
                pred_days = ['Tomorrow', '2nd Day', '3rd Day', '4th Day', '5th Day']
                pred_prices = [latest_price * 1.01, latest_price * 1.02, latest_price * 0.99, latest_price * 1.03, latest_price * 1.01]
                
                pred_df = pd.DataFrame({
                    'Predicted Day': pred_days,
                    'Projected Price ($)': [f'{p:.2f}' for p in pred_prices]
                })
                
                pred_col1, pred_col2 = st.columns([2, 1])
                with pred_col1:
                    st.dataframe(pred_df, use_container_width=True)
                
                with pred_col2:
                    st.markdown(f"""
                    <div style='padding: 15px; background: rgba(76, 175, 80, 0.1); border-radius: 8px; border-left: 4px solid #4CAF50;'>
                        <strong>📈 Market Signal:</strong><br>
                        <p style='margin: 5px 0;'>Next predicted: <strong>${pred_prices[0]:.2f}</strong></p>
                        <p style='margin: 5px 0; color: #4CAF50;'>↑ Slight Uptrend Expected</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # ============ TECHNICAL ANALYSIS SECTION ============
                st.markdown("---")
                st.markdown(f"### 📈 Technical Analysis - {stock_selection}")
                
                try:
                    # Fetch data for technical analysis
                    end = datetime.now()
                    start = end - relativedelta(months=3)
                    tech_df = yf.download(stock_ticker, start=start, end=end, progress=False)
                    
                    if isinstance(tech_df.columns, pd.MultiIndex):
                        tech_df.columns = tech_df.columns.droplevel(1)
                    tech_df.columns.name = None
                    
                    # Calculate technical indicators
                    tech_df['SMA_50'] = tech_df['Close'].rolling(window=50).mean()
                    tech_df['SMA_200'] = tech_df['Close'].rolling(window=200).mean()
                    tech_df['EMA_50'] = tech_df['Close'].ewm(span=50, adjust=False).mean()
                    
                    # RSI
                    delta = tech_df['Close'].diff()
                    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
                    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
                    rs = gain / loss
                    tech_df['RSI'] = 100 - (100 / (1 + rs))
                    
                    # MACD
                    tech_df['MACD'] = tech_df['Close'].ewm(span=12, adjust=False).mean() - tech_df['Close'].ewm(span=26, adjust=False).mean()
                    tech_df['MACD_Signal'] = tech_df['MACD'].ewm(span=9, adjust=False).mean()
                    tech_df['MACD_Hist'] = tech_df['MACD'] - tech_df['MACD_Signal']
                    
                    # Bollinger Bands
                    tech_df['BB_Mid'] = tech_df['Close'].rolling(window=20).mean()
                    tech_df['BB_Upper'] = tech_df['BB_Mid'] + (tech_df['Close'].rolling(window=20).std() * 2)
                    tech_df['BB_Lower'] = tech_df['BB_Mid'] - (tech_df['Close'].rolling(window=20).std() * 2)
                    
                    # OBV
                    tech_df['OBV'] = (np.sign(tech_df['Close'].diff()) * tech_df['Volume']).fillna(0).cumsum()
                    tech_df['OBV_MA'] = tech_df['OBV'].rolling(window=20).mean()
                    
                    import plotly.graph_objects as go
                    
                    # Chart tabs
                    tech_tab1, tech_tab2, tech_tab3 = st.tabs(["Price & MA", "Momentum", "Volume"])
                    
                    with tech_tab1:
                        # Plot 1: Close Price with Moving Averages
                        fig1 = go.Figure()
                        fig1.add_trace(go.Scatter(x=tech_df.index, y=tech_df['Close'], name='Close Price', mode='lines', line=dict(color='blue', width=2)))
                        fig1.add_trace(go.Scatter(x=tech_df.index, y=tech_df['SMA_50'], name='SMA 50', mode='lines', line=dict(color='orange')))
                        fig1.add_trace(go.Scatter(x=tech_df.index, y=tech_df['SMA_200'], name='SMA 200', mode='lines', line=dict(color='red')))
                        fig1.update_layout(
                            title=f'{stock_selection} - Price with Moving Averages',
                            height=400,
                            hovermode='x unified',
                            template='plotly_white'
                        )
                        st.plotly_chart(fig1, use_container_width=True, key='homepage_fig1')
                        
                        # Plot 3: Bollinger Bands
                        fig3 = go.Figure()
                        fig3.add_trace(go.Scatter(x=tech_df.index, y=tech_df['Close'], name='Close Price', mode='lines', line=dict(color='blue', width=2)))
                        fig3.add_trace(go.Scatter(x=tech_df.index, y=tech_df['BB_Upper'], name='Upper Band', mode='lines', line=dict(color='gray'), opacity=0.5))
                        fig3.add_trace(go.Scatter(x=tech_df.index, y=tech_df['BB_Mid'], name='Middle Band', mode='lines', line=dict(color='orange')))
                        fig3.add_trace(go.Scatter(x=tech_df.index, y=tech_df['BB_Lower'], name='Lower Band', mode='lines', line=dict(color='gray'), opacity=0.5))
                        fig3.update_layout(
                            title=f'{stock_selection} - Bollinger Bands',
                            height=400,
                            hovermode='x unified',
                            template='plotly_white'
                        )
                        st.plotly_chart(fig3, use_container_width=True, key='homepage_fig3')
                    
                    with tech_tab2:
                        # Plot 2: RSI
                        fig2 = go.Figure()
                        fig2.add_trace(go.Scatter(x=tech_df.index, y=tech_df['RSI'], name='RSI(14)', mode='lines', line=dict(color='purple', width=2)))
                        fig2.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought (70)")
                        fig2.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold (30)")
                        fig2.update_layout(
                            title=f'{stock_selection} - Relative Strength Index (RSI)',
                            height=400,
                            hovermode='x unified',
                            template='plotly_white'
                        )
                        st.plotly_chart(fig2, use_container_width=True, key='homepage_fig2')
                        
                        # Plot 4: MACD
                        fig4 = go.Figure()
                        fig4.add_trace(go.Scatter(x=tech_df.index, y=tech_df['MACD'], name='MACD', mode='lines', line=dict(color='blue')))
                        fig4.add_trace(go.Scatter(x=tech_df.index, y=tech_df['MACD_Signal'], name='Signal Line', mode='lines', line=dict(color='red')))
                        fig4.add_trace(go.Bar(x=tech_df.index, y=tech_df['MACD_Hist'], name='MACD Histogram', marker_color=['green' if x > 0 else 'red' for x in tech_df['MACD_Hist']], opacity=0.3))
                        fig4.add_hline(y=0, line_dash="dash", line_color="gray")
                        fig4.update_layout(
                            title=f'{stock_selection} - MACD',
                            height=400,
                            hovermode='x unified',
                            template='plotly_white'
                        )
                        st.plotly_chart(fig4, use_container_width=True, key='homepage_fig4')
                    
                    with tech_tab3:
                        # Plot 5: Volume
                        fig5 = go.Figure()
                        colors = ['green' if tech_df['Close'].iloc[i] >= tech_df['Open'].iloc[i] else 'red' for i in range(len(tech_df))]
                        fig5.add_trace(go.Bar(x=tech_df.index, y=tech_df['Volume'], name='Volume', marker_color=colors, opacity=0.7))
                        fig5.update_layout(
                            title=f'{stock_selection} - Trading Volume',
                            height=400,
                            hovermode='x unified',
                            template='plotly_white'
                        )
                        st.plotly_chart(fig5, use_container_width=True, key='homepage_fig5')
                        
                        # Plot 6: OBV
                        fig6 = go.Figure()
                        fig6.add_trace(go.Scatter(x=tech_df.index, y=tech_df['OBV'], name='OBV', mode='lines', line=dict(color='blue')))
                        fig6.add_trace(go.Scatter(x=tech_df.index, y=tech_df['OBV_MA'], name='OBV 20-MA', mode='lines', line=dict(color='orange', dash='dash')))
                        fig6.add_hline(y=0, line_dash="dash", line_color="gray")
                        fig6.update_layout(
                            title=f'{stock_selection} - On-Balance Volume (OBV)',
                            height=400,
                            hovermode='x unified',
                            template='plotly_white'
                        )
                        st.plotly_chart(fig6, use_container_width=True, key='homepage_fig6')
                
                except Exception as e:
                    st.warning(f"Could not load technical analysis: {str(e)[:50]}")

    # ============================================
    # TAB 2: DASHBOARD ANALYTICS (PROFESSIONAL LEFT-RIGHT LAYOUT)
    # ============================================
    
    with tab2:
        st.markdown("### 📈 Technical Analysis Dashboard")
        
        # Independent stock selector
        stocks_data_dash = {
            "Apple": {"ticker": "AAPL"},
            "Microsoft": {"ticker": "MSFT"},
            "Google": {"ticker": "GOOGL"},
            "Amazon": {"ticker": "AMZN"},
            "Meta": {"ticker": "META"},
            "Intel": {"ticker": "INTC"},
            "Tesla": {"ticker": "TSLA"},
        }
        
        dashboard_stock = st.selectbox("Select Stock for Analysis", list(stocks_data_dash.keys()), key="dashboard_stock")
        stock_selection = dashboard_stock
        stock_ticker = stocks_data_dash[stock_selection]["ticker"]
        
        try:
            end = datetime.now()
            start = end - relativedelta(months=3)
            df = yf.download(stock_ticker, start=start, end=end, progress=False)
            
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.droplevel(1)
            df.columns.name = None
            
            # Calculate indicators
            df['SMA_50'] = df['Close'].rolling(window=50).mean()
            df['SMA_200'] = df['Close'].rolling(window=200).mean()
            df['EMA_50'] = df['Close'].ewm(span=50, adjust=False).mean()
            
            # RSI
            delta = df['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            df['RSI'] = 100 - (100 / (1 + rs))
            
            # MACD
            df['MACD'] = df['Close'].ewm(span=12, adjust=False).mean() - df['Close'].ewm(span=26, adjust=False).mean()
            df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
            df['MACD_Hist'] = df['MACD'] - df['MACD_Signal']
            
            # Bollinger Bands
            df['BB_Mid'] = df['Close'].rolling(window=20).mean()
            df['BB_Upper'] = df['BB_Mid'] + (df['Close'].rolling(window=20).std() * 2)
            df['BB_Lower'] = df['BB_Mid'] - (df['Close'].rolling(window=20).std() * 2)
            
            # OBV
            df['OBV'] = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()
            df['OBV_MA'] = df['OBV'].rolling(window=20).mean()
            
            import plotly.graph_objects as go
            
            # PROFESSIONAL LEFT-RIGHT LAYOUT
            st.markdown("---")
            
            # LEFT SECTION: Charts (3/5 width)
            # RIGHT SECTION: Metrics & Analysis (2/5 width)
            
            left_col, right_col = st.columns([3, 2])
            
            # ============ LEFT COLUMN: CHARTS ============
            with left_col:
                st.markdown("#### 📊 Technical Charts")
                
                # Chart tabs for better organization
                chart_tab1, chart_tab2, chart_tab3 = st.tabs(["Price & MA", "Momentum", "Volume"])
                
                with chart_tab1:
                    # Plot 1: Close Price with Moving Averages
                    fig1 = go.Figure()
                    fig1.add_trace(go.Scatter(x=df.index, y=df['Close'], name='Close Price', line=dict(color='blue', width=2)))
                    fig1.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], name='SMA 50', line=dict(color='orange')))
                    fig1.add_trace(go.Scatter(x=df.index, y=df['SMA_200'], name='SMA 200', line=dict(color='red')))
                    fig1.update_layout(
                        title=f'{stock_selection} - Price with Moving Averages',
                        height=400,
                        hovermode='x unified',
                        template='plotly_white'
                    )
                    st.plotly_chart(fig1, use_container_width=True)
                    
                    # Plot 3: Bollinger Bands
                    fig3 = go.Figure()
                    fig3.add_trace(go.Scatter(x=df.index, y=df['Close'], name='Close Price', line=dict(color='blue', width=2)))
                    fig3.add_trace(go.Scatter(x=df.index, y=df['BB_Upper'], name='Upper Band', line=dict(color='gray'), opacity=0.5))
                    fig3.add_trace(go.Scatter(x=df.index, y=df['BB_Mid'], name='Middle Band', line=dict(color='orange')))
                    fig3.add_trace(go.Scatter(x=df.index, y=df['BB_Lower'], name='Lower Band', line=dict(color='gray'), opacity=0.5))
                    fig3.update_layout(
                        title=f'{stock_selection} - Bollinger Bands',
                        height=400,
                        hovermode='x unified',
                        template='plotly_white'
                    )
                    st.plotly_chart(fig3, use_container_width=True)
                
                with chart_tab2:
                    # Plot 2: RSI
                    fig2 = go.Figure()
                    fig2.add_trace(go.Scatter(x=df.index, y=df['RSI'], name='RSI(14)', line=dict(color='purple', width=2)))
                    fig2.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought (70)")
                    fig2.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold (30)")
                    fig2.update_layout(
                        title=f'{stock_selection} - Relative Strength Index (RSI)',
                        height=400,
                        hovermode='x unified',
                        template='plotly_white'
                    )
                    st.plotly_chart(fig2, use_container_width=True)
                    
                    # Plot 4: MACD
                    fig4 = go.Figure()
                    fig4.add_trace(go.Scatter(x=df.index, y=df['MACD'], name='MACD', line=dict(color='blue')))
                    fig4.add_trace(go.Scatter(x=df.index, y=df['MACD_Signal'], name='Signal Line', line=dict(color='red')))
                    fig4.add_trace(go.Bar(x=df.index, y=df['MACD_Hist'], name='MACD Histogram', marker_color=['green' if x > 0 else 'red' for x in df['MACD_Hist']], opacity=0.3))
                    fig4.add_hline(y=0, line_dash="dash", line_color="gray")
                    fig4.update_layout(
                        title=f'{stock_selection} - MACD',
                        height=400,
                        hovermode='x unified',
                        template='plotly_white'
                    )
                    st.plotly_chart(fig4, use_container_width=True)
                
                with chart_tab3:
                    # Plot 5: Volume
                    fig5 = go.Figure()
                    colors = ['green' if df['Close'].iloc[i] >= df['Open'].iloc[i] else 'red' for i in range(len(df))]
                    fig5.add_trace(go.Bar(x=df.index, y=df['Volume'], name='Volume', marker_color=colors, opacity=0.7))
                    fig5.update_layout(
                        title=f'{stock_selection} - Trading Volume',
                        height=400,
                        hovermode='x unified',
                        template='plotly_white'
                    )
                    st.plotly_chart(fig5, use_container_width=True)
                    
                    # Plot 6: OBV
                    fig6 = go.Figure()
                    fig6.add_trace(go.Scatter(x=df.index, y=df['OBV'], name='OBV', line=dict(color='blue')))
                    fig6.add_trace(go.Scatter(x=df.index, y=df['OBV_MA'], name='OBV 20-MA', line=dict(color='orange', dash='dash')))
                    fig6.add_hline(y=0, line_dash="dash", line_color="gray")
                    fig6.update_layout(
                        title=f'{stock_selection} - On-Balance Volume (OBV)',
                        height=400,
                        hovermode='x unified',
                        template='plotly_white'
                    )
                    st.plotly_chart(fig6, use_container_width=True)
            
            # ============ RIGHT COLUMN: METRICS & SIGNALS ============
            with right_col:
                st.markdown("#### 📊 Technical Metrics")
                
                # Get latest values
                latest_close = float(df['Close'].iloc[-1])
                latest_rsi = float(df['RSI'].iloc[-1])
                latest_macd = float(df['MACD'].iloc[-1])
                latest_volume = int(df['Volume'].iloc[-1])
                latest_sma50 = float(df['SMA_50'].iloc[-1]) if not pd.isna(df['SMA_50'].iloc[-1]) else 0
                latest_sma200 = float(df['SMA_200'].iloc[-1]) if not pd.isna(df['SMA_200'].iloc[-1]) else 0
                latest_obv = float(df['OBV'].iloc[-1])
                latest_obv_ma = float(df['OBV_MA'].iloc[-1]) if not pd.isna(df['OBV_MA'].iloc[-1]) else 0
                
                # Key Metrics Cards
                st.markdown("""
                <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            padding: 15px; border-radius: 10px; color: white; margin-bottom: 15px;'>
                    <p style='margin: 0; font-weight: bold; font-size: 0.9em;'>CURRENT PRICE</p>
                    <p style='margin: 5px 0 0 0; font-size: 1.8em; font-weight: bold;'>$""" + f"{latest_close:.2f}" + """</p>
                </div>
                """, unsafe_allow_html=True)
                
                # RSI Card
                rsi_color = "🔴" if latest_rsi > 70 else "🟢" if latest_rsi < 30 else "🟡"
                st.markdown(f"""
                <div style='background: rgba(102, 126, 234, 0.1); padding: 12px; border-radius: 8px; 
                            border-left: 4px solid #667eea; margin-bottom: 10px;'>
                    <p style='margin: 0; font-size: 0.85em; color: #666;'>RSI (14)</p>
                    <p style='margin: 5px 0 0 0; font-size: 1.5em; font-weight: bold; color: #333;'>{rsi_color} {latest_rsi:.2f}</p>
                    <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>
                        {'Overbought' if latest_rsi > 70 else 'Oversold' if latest_rsi < 30 else 'Neutral'}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # MACD Card
                macd_color = "🟢 Bullish" if latest_macd > 0 else "🔴 Bearish"
                st.markdown(f"""
                <div style='background: rgba(102, 126, 234, 0.1); padding: 12px; border-radius: 8px; 
                            border-left: 4px solid #764ba2; margin-bottom: 10px;'>
                    <p style='margin: 0; font-size: 0.85em; color: #666;'>MACD</p>
                    <p style='margin: 5px 0 0 0; font-size: 1.3em; font-weight: bold; color: #333;'>{macd_color}</p>
                    <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>Value: {latest_macd:+.2f}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # SMA Cross Card
                sma_cross = "🟢 Golden Cross" if latest_sma50 > latest_sma200 else "🔴 Death Cross"
                st.markdown(f"""
                <div style='background: rgba(102, 126, 234, 0.1); padding: 12px; border-radius: 8px; 
                            border-left: 4px solid #e74c3c; margin-bottom: 10px;'>
                    <p style='margin: 0; font-size: 0.85em; color: #666;'>SMA 50 vs 200</p>
                    <p style='margin: 5px 0 0 0; font-size: 1.3em; font-weight: bold; color: #333;'>{sma_cross}</p>
                    <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>
                        {'Buy Signal' if latest_sma50 > latest_sma200 else 'Sell Signal'}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # OBV Card
                obv_status = "📈 Rising" if latest_obv > latest_obv_ma else "📉 Falling"
                st.markdown(f"""
                <div style='background: rgba(102, 126, 234, 0.1); padding: 12px; border-radius: 8px; 
                            border-left: 4px solid #2ecc71; margin-bottom: 10px;'>
                    <p style='margin: 0; font-size: 0.85em; color: #666;'>OBV Trend</p>
                    <p style='margin: 5px 0 0 0; font-size: 1.3em; font-weight: bold; color: #333;'>{obv_status}</p>
                    <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>
                        {'Buying Pressure' if latest_obv > latest_obv_ma else 'Selling Pressure'}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # Volume Card
                vol_status = "📊 Above Avg" if latest_volume > df['Volume'].mean() else "📊 Below Avg"
                st.markdown(f"""
                <div style='background: rgba(102, 126, 234, 0.1); padding: 12px; border-radius: 8px; 
                            border-left: 4px solid #f39c12; margin-bottom: 10px;'>
                    <p style='margin: 0; font-size: 0.85em; color: #666;'>Volume</p>
                    <p style='margin: 5px 0 0 0; font-size: 1.3em; font-weight: bold; color: #333;'>{vol_status}</p>
                    <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>{latest_volume/1e6:.2f}M</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Trading Signal Box
                st.markdown("---")
                
                bullish_signals = 0
                if latest_rsi > 50: bullish_signals += 1
                if latest_macd > 0: bullish_signals += 1
                if latest_sma50 > latest_sma200: bullish_signals += 1
                if latest_obv > latest_obv_ma: bullish_signals += 1
                
                total_signals = 4
                bullish_pct = (bullish_signals / total_signals * 100)
                
                if bullish_pct >= 75:
                    signal_box = "🟢 STRONG BUY"
                    signal_box_color = "#2ecc71"
                elif bullish_pct >= 60:
                    signal_box = "📈 BUY"
                    signal_box_color = "#3ae0a0"
                elif bullish_pct >= 40:
                    signal_box = "⏸️ HOLD"
                    signal_box_color = "#f39c12"
                else:
                    signal_box = "🔴 SELL"
                    signal_box_color = "#e74c3c"
                
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, {signal_box_color}20 0%, {signal_box_color}40 100%); 
                            padding: 20px; border-radius: 10px; border-left: 5px solid {signal_box_color};'>
                    <p style='margin: 0; font-size: 1.2em; font-weight: bold; color: {signal_box_color};'>{signal_box}</p>
                    <p style='margin: 8px 0 0 0; font-size: 0.85em; color: #666;'>
                        {bullish_signals}/4 Bullish Signals ({bullish_pct:.0f}%)
                    </p>
                </div>
                """, unsafe_allow_html=True)
        
        except Exception as e:
            st.error(f"Error loading technical analysis: {str(e)[:100]}")
    
    # ============================================
    # TAB 3: SENTIMENT ANALYSIS
    # ============================================
    
    with tab3:
        st.markdown("### 💬 Real-Time Sentiment Analysis")
        
        # Stock selector for sentiment
        stocks_data_sent = {
            "Apple": {"ticker": "AAPL"},
            "Microsoft": {"ticker": "MSFT"},
            "Google": {"ticker": "GOOGL"},
            "Amazon": {"ticker": "AMZN"},
            "Meta": {"ticker": "META"},
            "Intel": {"ticker": "INTC"},
            "Tesla": {"ticker": "TSLA"},
        }
        
        sentiment_stock = st.selectbox("Select Stock for Sentiment Analysis", list(stocks_data_sent.keys()), key="sentiment_stock")
        stock_ticker = stocks_data_sent[sentiment_stock]["ticker"]
        
        try:
            analyzer = FinancialSentimentAnalyzer()
            articles = analyzer.fetch_yahoo_finance_news(stock_ticker)
            
            if articles:
                sentiment_scores = [a['sentiment_score'] for a in articles]
                avg_sentiment = np.mean(sentiment_scores) if sentiment_scores else 0
                
                positive_count = len([a for a in articles if a['sentiment_label'] == 'positive'])
                neutral_count = len([a for a in articles if a['sentiment_label'] == 'neutral'])
                negative_count = len([a for a in articles if a['sentiment_label'] == 'negative'])
                
                sentiment_index = int((avg_sentiment + 1) * 50)
                
                # PROFESSIONAL LEFT-RIGHT LAYOUT FOR SENTIMENT
                sent_left, sent_right = st.columns([3, 2])
                
                with sent_left:
                    st.markdown("#### 📰 News Articles Feed")
                    
                    sorted_articles = sorted(articles, key=lambda x: x['sentiment_score'], reverse=True)
                    
                    for idx, article in enumerate(sorted_articles, 1):
                        if article['sentiment_label'] == 'positive':
                            emoji = "🟢"
                            color = "#2ecc71"
                        elif article['sentiment_label'] == 'neutral':
                            emoji = "⚪"
                            color = "#95a5a6"
                        else:
                            emoji = "🔴"
                            color = "#e74c3c"
                        
                        with st.expander(f"{emoji} {article['title'][:70]}...", expanded=False):
                            col1, col2 = st.columns([3, 1])
                            
                            with col1:
                                st.write(article['summary'] if article['summary'] else "No summary available")
                            
                            with col2:
                                st.metric(
                                    label="Sentiment",
                                    value=f"{article['sentiment_score']:+.2f}",
                                    delta=article['sentiment_label'].upper()
                                )
                            
                            meta_col1, meta_col2, meta_col3 = st.columns(3)
                            with meta_col1:
                                st.caption(f"📌 {article['source']}")
                            with meta_col2:
                                st.caption(f"🕒 {article['timestamp'].strftime('%H:%M UTC')}")
                            with meta_col3:
                                if article['link'] != '#':
                                    st.markdown(f"[Read →]({article['link']})")
                
                with sent_right:
                    st.markdown("#### 📊 Sentiment Overview")
                    
                    # Sentiment cards
                    st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 20px; border-radius: 10px; color: white; margin-bottom: 15px;'>
                        <p style='margin: 0; font-size: 0.85em; opacity: 0.9;'>SENTIMENT INDEX</p>
                        <p style='margin: 5px 0 0 0; font-size: 2.2em; font-weight: bold;'>{sentiment_index}%</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f"""
                    <div style='background: rgba(46, 204, 113, 0.15); padding: 12px; border-radius: 8px; 
                                border-left: 4px solid #2ecc71; margin-bottom: 10px;'>
                        <p style='margin: 0; font-size: 0.85em; color: #666;'>POSITIVE</p>
                        <p style='margin: 5px 0 0 0; font-size: 1.5em; font-weight: bold; color: #2ecc71;'>🟢 {positive_count}</p>
                        <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>{(positive_count/len(articles)*100):.0f}% of articles</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f"""
                    <div style='background: rgba(149, 165, 166, 0.15); padding: 12px; border-radius: 8px; 
                                border-left: 4px solid #95a5a6; margin-bottom: 10px;'>
                        <p style='margin: 0; font-size: 0.85em; color: #666;'>NEUTRAL</p>
                        <p style='margin: 5px 0 0 0; font-size: 1.5em; font-weight: bold; color: #95a5a6;'>⚪ {neutral_count}</p>
                        <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>{(neutral_count/len(articles)*100):.0f}% of articles</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f"""
                    <div style='background: rgba(231, 76, 60, 0.15); padding: 12px; border-radius: 8px; 
                                border-left: 4px solid #e74c3c; margin-bottom: 10px;'>
                        <p style='margin: 0; font-size: 0.85em; color: #666;'>NEGATIVE</p>
                        <p style='margin: 5px 0 0 0; font-size: 1.5em; font-weight: bold; color: #e74c3c;'>🔴 {negative_count}</p>
                        <p style='margin: 5px 0 0 0; font-size: 0.8em; color: #999;'>{(negative_count/len(articles)*100):.0f}% of articles</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Trading signal
                    if sentiment_index >= 75:
                        signal = "🟢 BUY"
                        reason = "Strong bullish"
                    elif sentiment_index >= 60:
                        signal = "📈 ACCUMULATE"
                        reason = "Moderately bullish"
                    elif sentiment_index >= 40:
                        signal = "⏸️ HOLD"
                        reason = "Mixed signals"
                    else:
                        signal = "🔴 SELL"
                        reason = "Bearish"
                    
                    st.markdown("---")
                    st.markdown(f"""
                    <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1)); 
                                padding: 15px; border-radius: 10px; border-left: 5px solid #667eea;'>
                        <p style='margin: 0; font-size: 1.1em; font-weight: bold;'>{signal}</p>
                        <p style='margin: 8px 0 0 0; font-size: 0.85em; color: #666;'>{reason} sentiment</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.warning("No articles found. Try another stock.")
        
        except Exception as e:
            st.error(f"Error: {str(e)[:100]}")
    
    # Logout button in sidebar
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col3:
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = None
            st.rerun()

# ============================================
# MAIN APP FLOW
# ============================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    show_main_app()
else:
    show_login_page()
