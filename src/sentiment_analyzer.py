import pandas as pd
import numpy as np
from datetime import timedelta

def analyze_sentiment(text):
    """
    Rule-based sentiment analysis function
    
    Args:
        text (str): Input text to analyze
        
    Returns:
        str: 'Positive', 'Negative', or 'Neutral'
    """
    if pd.isna(text):
        return 'Neutral'
    
    text = str(text).lower()
    
    # Positive indicators
    positive_words = [
        'great', 'good', 'excellent', 'wonderful', 'amazing', 'fantastic',
        'thank', 'thanks', 'appreciate', 'love', 'enjoyed', 'happy',
        'successful', 'congratulations', 'well done', 'perfect', 'awesome',
        'helpful', 'pleasure', 'excited', 'looking forward', 'glad',
        'best', 'outstanding', 'superb', 'brilliant', 'magnificent'
    ]
    
    # Negative indicators
    negative_words = [
        'bad', 'terrible', 'awful', 'hate', 'angry', 'frustrated', 'disappointed',
        'unfortunately', 'problem', 'issue', 'concern', 'worried', 'sorry',
        'apologize', 'mistake', 'error', 'wrong', 'failed', 'trouble',
        'fuck', 'shit', 'damn', 'ass', 'bitch', 'pissed', 'annoyed',
        'horrible', 'disgusting', 'pathetic', 'useless', 'stupid'
    ]
    
    # Count sentiment words
    pos_count = sum(1 for word in positive_words if word in text)
    neg_count = sum(1 for word in negative_words if word in text)
    
    # Additional context patterns
    negative_patterns = [
        'can\'t', 'cannot', 'unable to', 'won\'t work', 'too late',
        'not going to work', 'doesn\'t work', 'failed to', 'missed'
    ]
    
    positive_patterns = [
        'let me know', 'please', 'would like', 'hope you',
        'looking forward', 'excited to', 'happy to', 'glad to'
    ]
    
    for pattern in negative_patterns:
        if pattern in text:
            neg_count += 1
    
    for pattern in positive_patterns:
        if pattern in text:
            pos_count += 1
    
    # Determine sentiment based on counts
    if neg_count > pos_count:
        return 'Negative'
    elif pos_count > neg_count:
        return 'Positive'
    else:
        return 'Neutral'

def apply_sentiment_analysis(df):
    """
    Apply sentiment analysis to the entire dataframe
    
    Args:
        df (DataFrame): Input dataframe with 'message' column
        
    Returns:
        DataFrame: Dataframe with added 'sentiment' and 'score' columns
    """
    print("🔍 Applying sentiment analysis...")
    
    # Apply sentiment analysis
    df['sentiment'] = df['message'].apply(analyze_sentiment)
    
    # Create scoring mapping
    score_mapping = {'Positive': 1, 'Negative': -1, 'Neutral': 0}
    df['score'] = df['sentiment'].map(score_mapping)
    
    # Display sentiment distribution
    sentiment_counts = df['sentiment'].value_counts()
    print(f"\n📊 Sentiment Distribution:")
    for sentiment, count in sentiment_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  {sentiment}: {count} ({percentage:.1f}%)")
    
    return df

def calculate_monthly_scores(df):
    """
    Calculate monthly sentiment scores for each employee
    
    Args:
        df (DataFrame): Input dataframe with sentiment scores
        
    Returns:
        DataFrame: Monthly aggregated scores by employee
    """
    # Extract time features
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['month_year'] = df['date'].dt.to_period('M')
    
    # Group by employee and month to calculate monthly scores
    monthly_scores = df.groupby(['employee', 'month_year'])['score'].sum().reset_index()
    monthly_scores.columns = ['employee', 'month_year', 'monthly_score']
    
    print(f"📅 Monthly scores calculated for {len(monthly_scores)} employee-months")
    print(f"Score range: {monthly_scores['monthly_score'].min()} to {monthly_scores['monthly_score'].max()}")
    
    return monthly_scores

def identify_flight_risks(df):
    """
    Identify employees with 4+ negative messages in any 30-day rolling period
    
    Args:
        df (DataFrame): Input dataframe with sentiment analysis
        
    Returns:
        list: List of employee names flagged as flight risk
    """
    print("🚨 Identifying flight risk employees...")
    
    flight_risks = set()
    
    # Get only negative messages
    negative_msgs = df[df['sentiment'] == 'Negative'].copy()
    negative_msgs = negative_msgs.sort_values('date')
    
    print(f"Total negative messages: {len(negative_msgs)}")
    
    # Check each employee
    for employee in negative_msgs['employee'].unique():
        emp_negs = negative_msgs[negative_msgs['employee'] == employee].copy()
        emp_negs = emp_negs.sort_values('date')
        
        # Rolling 30-day window check
        for i in range(len(emp_negs)):
            start_date = emp_negs.iloc[i]['date']
            end_date = start_date + timedelta(days=30)
            
            # Count negatives in this 30-day window
            window_negatives = emp_negs[
                (emp_negs['date'] >= start_date) & 
                (emp_negs['date'] <= end_date)
            ]
            
            if len(window_negatives) >= 4:
                flight_risks.add(employee)
                print(f"⚠️ FLIGHT RISK: {employee} - {len(window_negatives)} negative messages between {start_date.date()} and {end_date.date()}")
                break
    
    return list(flight_risks)