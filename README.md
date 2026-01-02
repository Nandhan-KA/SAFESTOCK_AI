# SafeStock AI

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13-orange?logo=tensorflow)](https://www.tensorflow.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40-red?logo=streamlit)](https://streamlit.io/)
[![GitHub](https://img.shields.io/badge/GitHub-Nandhan--KA-black?logo=github)](https://github.com/Nandhan-KA)
[![Windows](https://img.shields.io/badge/Windows-Supported-blue?logo=windows)](https://www.microsoft.com/en-us/windows)
[![Linux](https://img.shields.io/badge/Linux-Ubuntu-critical?logo=linux)](https://www.linux.org/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)](https://github.com/Nandhan-KA/SafeStock-AI)

**Stock price prediction using Machine Learning & Sentimental Analysis**

## Overview

Stockprice AI is a comprehensive stock market analysis and prediction tool that leverages deep learning models to forecast stock prices and incorporates real-time sentiment analysis from news sources and social media. The application provides interactive visualizations, historical analysis, and predictive insights for multiple stocks including Apple, Google, Microsoft, Amazon, Meta, Intel, and Tesla.

## Features

- **LSTM-Based Price Prediction**: Trained deep learning models for accurate stock price forecasting
- **Real-Time Sentiment Analysis**: Analyzes news headlines and sentiment to gauge market sentiment
- **Interactive Dashboard**: User-friendly web interface built with Streamlit
- **Multiple Stock Support**: Pre-trained models for 7 major tech stocks
- **Historical Data Analysis**: Comprehensive historical price trends and patterns
- **News Integration**: Real-time news fetching and sentiment scoring
- **Responsive Visualization**: Interactive charts and graphs using Plotly
- **Model Transparency**: Clear model information and prediction confidence metrics

## Supported Stocks

- Apple (AAPL)
- Google (GOOGL)
- Microsoft (MSFT)
- Amazon (AMZN)
- Meta (META)
- Intel (INTC)
- Tesla (TSLA)

## Installation

### Requirements

- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/Nandhan-KA/SafeStock-AI.git
cd SafeStock-AI
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

Or use the included package installer:
```bash
python install_packages.py
```

3. **Set up environment variables**
Create a `.env` file in the root directory with your API keys:
```
NEWS_API_KEY=your_newsapi_key_here
```

## Usage

### Running the Application

Start the Streamlit web application:
```bash
streamlit run streamlit_app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Web Interface

1. **Select a Stock**: Choose from the dropdown menu
2. **View Predictions**: See predicted prices for the next days
3. **Analyze Sentiment**: Review real-time market sentiment
4. **Historical Analysis**: Examine historical price trends
5. **Model Details**: View model architecture and performance metrics

## Project Structure

```
SafeStock-AI/
├── streamlit_app.py              # Main web application
├── sentiment_analyzer.py          # Sentiment analysis module
├── sentiment_data_integration.py  # Real-time data integration
├── install_packages.py            # Dependency installer
├── requirements.txt               # Python dependencies
├── models/                        # Pre-trained LSTM models
│   ├── Apple_Model.h5
│   ├── Google_Model.h5
│   ├── Microsoft-LSTM-Model.h5
│   ├── Amazon-LSTM-Model.h5
│   ├── Meta-LSTM-Model.h5
│   ├── Intel-2nd-LSTM-Model.h5
│   └── 3rd-Tesla-LSTM-Model.h5
└── README.md                      # This file
```

## Key Dependencies

- **streamlit**: Web application framework
- **tensorflow & keras**: Deep learning models
- **pandas & numpy**: Data processing
- **plotly**: Interactive visualizations
- **scikit-learn**: Machine learning utilities
- **yfinance**: Real-time stock data
- **nltk & textblob**: Natural language processing
- **feedparser & newsapi**: News data sources
- **requests & beautifulsoup4**: Web scraping

## Models

The application uses LSTM (Long Short-Term Memory) neural networks trained on historical stock data. Each model is optimized for its respective stock and trained to recognize patterns in:

- Historical price movements
- Trading volume
- Temporal patterns
- Market trends

### Model Performance

Models are trained on 5+ years of historical data with a 80-20 train-test split. Performance is evaluated using:
- Mean Squared Error (MSE)
- Mean Absolute Percentage Error (MAPE)
- R² Score

## Sentiment Analysis

Real-time sentiment analysis is performed on:
- Financial news articles
- Market-related RSS feeds
- News headlines from multiple sources

Sentiment scores range from -1 (very negative) to +1 (very positive), providing insights into market sentiment that complement price predictions.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bug reports and feature suggestions.

## License

This project is licensed under the MIT License. See LICENSE file for details.

## Author

**Nandhan KA**
- GitHub: [@Nandhan-KA](https://github.com/Nandhan-KA)
- Email: developer.nandhank@gmail.com

## Disclaimer

This application is for educational and informational purposes only. Stock market predictions are inherently uncertain and should not be used as the sole basis for investment decisions. Always conduct thorough research and consult with financial advisors before making investment decisions.

## Support

For issues, questions, or suggestions, please contact:
- Email: developer.nandhank@gmail.com
- GitHub Issues: [Create an issue](https://github.com/Nandhan-KA/SafeStock-AI/issues)

---

**Last Updated**: January 2, 2026
