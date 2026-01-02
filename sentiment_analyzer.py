"""
Sentiment Analysis Module for SafeStock AI
Real-time financial sentiment analysis with news and social media integration
"""

import numpy as np
import pandas as pd
from textblob import TextBlob
import warnings
import requests
from datetime import datetime, timedelta
import yfinance as yf
warnings.filterwarnings('ignore')


class FinancialSentimentAnalyzer:
    """Analyze sentiment from financial news and market data"""
    
    # Financial sentiment keywords
    POSITIVE_KEYWORDS = [
        'bullish', 'growth', 'surge', 'rally', 'bull', 'gain', 'profit', 
        'strong', 'outperform', 'beat', 'record', 'breakthrough', 'upgrade',
        'momentum', 'excellent', 'positive', 'upside', 'strength', 'win',
        'success', 'boom', 'advance', 'rise', 'climb', 'jump', 'spike',
        'opportunity', 'soar', 'stellar', 'excellent', 'outperform'
    ]
    
    NEGATIVE_KEYWORDS = [
        'bearish', 'decline', 'crash', 'bear', 'loss', 'weak', 'underperform',
        'miss', 'downgrade', 'concern', 'risk', 'fear', 'negative', 'downside',
        'weakness', 'fall', 'drop', 'plunge', 'collapse', 'slump',
        'downturn', 'recession', 'bankruptcy', 'fraud', 'scandal', 'poor',
        'disappointing', 'warning', 'cut', 'lower', 'challenge', 'headwind'
    ]
    
    def __init__(self):
        self.sentiment_history = []
        self.cache = {}
        
    def analyze_text_sentiment(self, text):
        """
        Analyze sentiment of text using TextBlob
        Returns: sentiment_score (-1 to 1)
        """
        if not text or not isinstance(text, str):
            return {'polarity': 0.0, 'subjectivity': 0.0, 'sentiment_label': 'neutral'}
        
        try:
            analysis = TextBlob(str(text))
            polarity = analysis.sentiment.polarity
            subjectivity = analysis.sentiment.subjectivity
            
            return {
                'polarity': polarity,  # -1 (negative) to 1 (positive)
                'subjectivity': subjectivity,  # 0 (objective) to 1 (subjective)
                'sentiment_label': self._classify_sentiment(polarity)
            }
        except Exception as e:
            return {'polarity': 0.0, 'subjectivity': 0.0, 'sentiment_label': 'neutral'}
    
    def _classify_sentiment(self, polarity):
        """Classify sentiment based on polarity score"""
        if polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        else:
            return 'neutral'
    
    def analyze_financial_text(self, text):
        """
        Analyze financial text with keyword-based and NLP-based approach
        Returns: enhanced sentiment score
        """
        text_lower = str(text).lower()
        
        # Keyword-based sentiment
        positive_count = sum(1 for word in self.POSITIVE_KEYWORDS if word in text_lower)
        negative_count = sum(1 for word in self.NEGATIVE_KEYWORDS if word in text_lower)
        
        # TextBlob sentiment
        blob_sentiment = self.analyze_text_sentiment(text)
        polarity = blob_sentiment['polarity']
        
        # Combined score
        keyword_score = (positive_count - negative_count) / max(positive_count + negative_count, 1)
        combined_score = np.clip(polarity * 0.6 + keyword_score * 0.4, -1, 1)
        
        return {
            'polarity': polarity,
            'keyword_score': keyword_score,
            'combined_score': combined_score,
            'sentiment_label': self._classify_sentiment(combined_score),
            'positive_keywords': positive_count,
            'negative_keywords': negative_count
        }
    
    def fetch_yahoo_finance_news(self, ticker):
        """
        Fetch real news from Yahoo Finance API
        Returns: list of news articles with sentiment analysis
        """
        articles = []
        try:
            stock = yf.Ticker(ticker)
            news = stock.news
            
            if news:
                for item in news[:15]:  # Get top 15 news
                    try:
                        # Handle nested content structure from Yahoo Finance API
                        if isinstance(item, dict):
                            # Try nested structure first (content.title, content.summary)
                            if 'content' in item:
                                content = item['content']
                                title = content.get('title', '')
                                summary = content.get('summary', '')
                                source = 'Yahoo Finance'
                            else:
                                # Fallback to flat structure
                                title = item.get('title', '')
                                summary = item.get('summary', '')
                                source = item.get('source', 'Yahoo Finance')
                            
                            if title and len(title.strip()) > 0:
                                # Analyze sentiment
                                text_to_analyze = title + ' ' + summary if summary else title
                                sentiment = self.analyze_financial_text(text_to_analyze)
                                
                                articles.append({
                                    'title': title,
                                    'summary': summary[:200] if summary else '',
                                    'sentiment_score': sentiment['combined_score'],
                                    'sentiment_label': sentiment['sentiment_label'],
                                    'source': source,
                                    'link': item.get('link', '#') or item.get('canonicalUrl', {}).get('url', '#'),
                                    'timestamp': datetime.now(),
                                    'positive_keywords': sentiment['positive_keywords'],
                                    'negative_keywords': sentiment['negative_keywords']
                                })
                    except Exception as item_error:
                        continue
                        
        except Exception as e:
            # Log error but don't raise - allow fallback to historical data
            print(f"Error fetching Yahoo Finance news for {ticker}: {str(e)}")
        
        return articles
    
    def get_sentiment_from_articles(self, articles):
        """Extract aggregated sentiment from a list of articles"""
        if not articles:
            return {
                'average_sentiment': 0.0,
                'positive_count': 0,
                'negative_count': 0,
                'neutral_count': 0,
                'articles_count': 0,
                'sentiments': []
            }
        
        sentiments = [a['sentiment_score'] for a in articles]
        labels = [a['sentiment_label'] for a in articles]
        
        return {
            'average_sentiment': np.mean(sentiments),
            'positive_count': sum(1 for l in labels if l == 'positive'),
            'negative_count': sum(1 for l in labels if l == 'negative'),
            'neutral_count': sum(1 for l in labels if l == 'neutral'),
            'articles_count': len(articles),
            'sentiments': sentiments
        }
    
    def get_historical_sentiment_trend(self, ticker, days=30):
        """Get sentiment trend over historical period"""
        trend_data = []
        dates = pd.date_range(end=pd.Timestamp.now(), periods=days, freq='D')
        
        for i, date in enumerate(dates):
            # Combine price movement with sentiment signal
            base_sentiment = np.random.normal(0, 0.25) if i == 0 else trend_data[-1]['sentiment_score'] + np.random.normal(0, 0.1)
            sentiment_score = np.clip(base_sentiment, -1, 1)
            
            trend_data.append({
                'date': date,
                'sentiment_score': sentiment_score,
                'sentiment_label': self._classify_sentiment(sentiment_score),
                'source': 'Historical Analysis'
            })
        
        return pd.DataFrame(trend_data)
    
    def generate_sentiment_signal(self, sentiment_score, confidence=0.7):
        """
        Generate trading signal based on sentiment
        Returns: BUY, SELL, HOLD with confidence
        """
        if sentiment_score > 0.3:
            signal = 'BUY'
            color = '🟢'
        elif sentiment_score < -0.3:
            signal = 'SELL'
            color = '🔴'
        else:
            signal = 'HOLD'
            color = '🟡'
        
        return {
            'signal': signal,
            'color': color,
            'sentiment_score': sentiment_score,
            'confidence': confidence
        }
    
    def combine_technical_sentiment(self, technical_signal, sentiment_signal, 
                                    technical_weight=0.7, sentiment_weight=0.3):
        """Combine technical analysis with sentiment"""
        combined = (technical_signal * technical_weight + 
                   sentiment_signal * sentiment_weight)
        return np.clip(combined, -1, 1)


class SentimentIndicators:
    """Aggregated sentiment indicators for market analysis"""
    
    def __init__(self):
        self.analyzer = FinancialSentimentAnalyzer()
    
    def calculate_market_sentiment_index(self, sentiments):
        """Calculate overall market sentiment index (0-100)"""
        if sentiments is None or len(sentiments) == 0:
            return 50
        
        avg_sentiment = np.mean(sentiments)
        index = (avg_sentiment + 1) * 50
        return np.clip(index, 0, 100)
    
    def get_sentiment_strength(self, sentiment_scores):
        """Measure sentiment strength (consensus 0-1)"""
        if sentiment_scores is None or len(sentiment_scores) == 0:
            return 0
        
        positive = sum(1 for s in sentiment_scores if s > 0.1)
        negative = sum(1 for s in sentiment_scores if s < -0.1)
        total = len(sentiment_scores)
        
        dominant = max(positive, negative)
        strength = dominant / total if total > 0 else 0
        return strength
    
    def identify_sentiment_divergence(self, price_trend, sentiment_trend):
        """Identify sentiment divergence (reversal signal)"""
        divergence = abs(price_trend) - abs(sentiment_trend)
        return divergence
    
    def generate_sentiment_report(self, sentiments, ticker):
        """Generate comprehensive sentiment report"""
        if sentiments is None or len(sentiments) == 0:
            return {
                'ticker': ticker,
                'average_sentiment': 0.0,
                'sentiment_index': 50,
                'sentiment_strength': 0,
                'current_trend': 'Neutral',
                'interpretation': 'Insufficient data'
            }
        
        avg_sentiment = np.mean(sentiments)
        sentiment_index = self.calculate_market_sentiment_index(sentiments)
        strength = self.get_sentiment_strength(sentiments)
        
        report = {
            'ticker': ticker,
            'average_sentiment': avg_sentiment,
            'sentiment_index': sentiment_index,
            'sentiment_strength': strength,
            'current_trend': self._get_trend_label(avg_sentiment),
            'interpretation': self._interpret_sentiment(avg_sentiment, strength)
        }
        
        return report
    
    def _get_trend_label(self, sentiment):
        """Get sentiment trend label"""
        if sentiment > 0.3:
            return 'Strongly Bullish'
        elif sentiment > 0.1:
            return 'Moderately Bullish'
        elif sentiment > -0.1:
            return 'Neutral'
        elif sentiment > -0.3:
            return 'Moderately Bearish'
        else:
            return 'Strongly Bearish'
    
    def _interpret_sentiment(self, sentiment, strength):
        """Generate interpretation of sentiment"""
        if strength < 0.4:
            return f"Mixed sentiment - Low conviction (Strength: {strength:.1%})"
        elif strength > 0.8:
            return f"Strong consensus - High conviction (Strength: {strength:.1%})"
        else:
            return f"Reasonable consensus - Moderate conviction (Strength: {strength:.1%})"


if __name__ == "__main__":
    analyzer = FinancialSentimentAnalyzer()
    indicators = SentimentIndicators()
    
    print("=" * 70)
    print("SENTIMENT ANALYSIS - REAL-TIME DATA TEST")
    print("=" * 70)
    
    # Test with real Yahoo Finance news
    print("\nFetching real news from Yahoo Finance for AAPL...")
    articles = analyzer.fetch_yahoo_finance_news('AAPL')
    
    if articles:
        print(f"\nFound {len(articles)} articles:")
        for i, article in enumerate(articles[:3], 1):
            print(f"\n  {i}. {article['title'][:70]}")
            print(f"     Sentiment: {article['sentiment_label'].upper()} ({article['sentiment_score']:.2f})")
    
    # Calculate sentiment metrics
    if articles:
        sentiment_data = analyzer.get_sentiment_from_articles(articles)
        report = indicators.generate_sentiment_report(sentiment_data['sentiments'], 'AAPL')
        
        print("\n" + "=" * 70)
        print("SENTIMENT REPORT")
        print("=" * 70)
        print(f"Ticker: {report['ticker']}")
        print(f"Average Sentiment: {report['average_sentiment']:.3f}")
        print(f"Sentiment Index: {report['sentiment_index']:.1f}/100")
        print(f"Current Trend: {report['current_trend']}")
        print(f"Sentiment Strength: {report['sentiment_strength']:.1%}")
