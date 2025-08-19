# """
# Employee Ranking and Analysis Module
# """
# import pandas as pd
# import numpy as np

# def generate_monthly_rankings(monthly_scores):
#     """
#     Generate top 3 positive and negative employees for each month
    
#     Args:
#         monthly_scores (DataFrame): Monthly aggregated scores
        
#     Returns:
#         dict: Monthly rankings organized by month
#     """
#     print("🏆 Generating monthly employee rankings...")
    
#     rankings = {}
    
#     for month in monthly_scores['month_year'].unique():
#         month_data = monthly_scores[monthly_scores['month_year'] == month].copy()
        
#         # Sort by score (descending) then by name (ascending)
#         month_data_sorted = month_data.sort_values(['monthly_score', 'employee'], 
#                                                   ascending=[False, True])
        
#         # Top 3 positive (highest scores)
#         top_positive = month_data_sorted.head(3)
        
#         # Top 3 negative (lowest scores)  
#         top_negative = month_data_sorted.tail(3)
        
#         rankings[month] = {
#             'top_positive': top_positive,
#             'top_negative': top_negative,
#             'month_stats': {
#                 'total_employees': len(month_data),
#                 'avg_score': month_data['monthly_score'].mean(),
#                 'max_score': month_data['monthly_score'].max(),
#                 'min_score': month_data['monthly_score'].min()
#             }
#         }
    
#     return rankings

# def print_monthly_rankings(rankings):
#     """
#     Print formatted monthly rankings
    
#     Args:
#         rankings (dict): Monthly rankings dictionary
#     """
#     print("\n🏆 MONTHLY EMPLOYEE RANKINGS")
#     print("=" * 60)
    
#     for month, ranking in rankings.items():
#         print(f"\n📅 {month}:")
#         print(f"   📊 Month Statistics:")
#         stats = ranking['month_stats']
#         print(f"     • Total Employees: {stats['total_employees']}")
#         print(f"     • Average Score: {stats['avg_score']:.2f}")
#         print(f"     • Score Range: {stats['min_score']} to {stats['max_score']}")
        
#         print("   🥇 Top 3 Positive Employees:")
#         for i, (_, row) in enumerate(ranking['top_positive'].iterrows(), 1):
#             print(f"     {i}. {row['employee']} (Score: {row['monthly_score']})")
        
#         print("   🔴 Top 3 Negative Employees:")
#         negative_sorted = ranking['top_negative'].sort_values('monthly_score', ascending=True)
#         for i, (_, row) in enumerate(negative_sorted.iterrows(), 1):
#             print(f"     {i}. {row['employee']} (Score: {row['monthly_score']})")

# def calculate_overall_rankings(df):
#     """
#     Calculate overall employee rankings across all time periods
    
#     Args:
#         df (DataFrame): Main dataframe with sentiment scores
        
#     Returns:
#         dict: Overall ranking results
#     """
#     print("📈 Calculating overall employee rankings...")
    
#     # Calculate comprehensive employee statistics
#     employee_stats = df.groupby('employee').agg({
#         'score': ['sum', 'mean', 'count', 'std'],
#         'sentiment': [
#             lambda x: (x == 'Positive').sum(),
#             lambda x: (x == 'Negative').sum(),
#             lambda x: (x == 'Neutral').sum()
#         ],
#         'message': ['count'],
#         'date': ['min', 'max']
#     }).round(3)
    
#     # Flatten column names
#     employee_stats.columns = [
#         'total_score', 'avg_score', 'score_count', 'score_std',
#         'positive_count', 'negative_count', 'neutral_count',
#         'message_count', 'first_message', 'last_message'
#     ]
    
#     employee_stats = employee_stats.reset_index()
    
#     # Calculate additional metrics
#     employee_stats['positive_ratio'] = employee_stats['positive_count'] / employee_stats['message_count']
#     employee_stats['negative_ratio'] = employee_stats['negative_count'] / employee_stats['message_count']
#     employee_stats['activity_span_days'] = (employee_stats['last_message'] - employee_stats['first_message']).dt.days
    
#     # Overall rankings
#     overall_positive = employee_stats.sort_values(['total_score', 'employee'], ascending=[False, True]).head(10)
#     overall_negative = employee_stats.sort_values(['total_score', 'employee'], ascending=[True, True]).head(10)
#     most_active = employee_stats.sort_values(['message_count', 'employee'], ascending=[False, True]).head(10)
    
#     return {
#         'employee_stats': employee_stats,
#         'top_positive': overall_positive,
#         'top_negative': overall_negative,
#         'most_active': most_active
#     }

# def print_overall_rankings(ranking_results):
#     """
#     Print formatted overall rankings
    
#     Args:
#         ranking_results (dict): Results from calculate_overall_rankings
#     """
#     print("\n🌟 OVERALL EMPLOYEE PERFORMANCE RANKINGS")
#     print("=" * 60)
    
#     print("\n🥇 TOP 10 POSITIVE PERFORMERS (Total Score):")
#     for i, (_, row) in enumerate(ranking_results['top_positive'].iterrows(), 1):
#         print(f"  {i:2d}. {row['employee']:20s} | Score: {row['total_score']:4.0f} | Messages: {row['message_count']:3.0f} | Pos%: {row['positive_ratio']:.1%}")
    
#     print("\n🔴 TOP 10 NEGATIVE PERFORMERS (Total Score):")
#     for i, (_, row) in enumerate(ranking_results['top_negative'].iterrows(), 1):
#         print(f"  {i:2d}. {row['employee']:20s} | Score: {row['total_score']:4.0f} | Messages: {row['message_count']:3.0f} | Neg%: {row['negative_ratio']:.1%}")
    
#     print("\n📊 TOP 10 MOST ACTIVE EMPLOYEES:")
#     for i, (_, row) in enumerate(ranking_results['most_active'].iterrows(), 1):
#         print(f"  {i:2d}. {row['employee']:20s} | Messages: {row['message_count']:3.0f} | Avg Score: {row['avg_score']:5.2f} | Active Days: {row['activity_span_days']:3.0f}")

# def analyze_employee_consistency(df):
#     """
#     Analyze consistency of employee sentiment over time
    
#     Args:
#         df (DataFrame): Main dataframe with sentiment data
        
#     Returns:
#         DataFrame: Consistency analysis results
#     """
#     print("📊 Analyzing employee sentiment consistency...")
    
#     consistency_results = []
    
#     for employee in df['employee'].unique():
#         emp_data = df[df['employee'] == employee].copy()
#         emp_data = emp_data.sort_values('date')
        
#         if len(emp_data) >= 3:  # Need at least 3 messages for consistency analysis
#             scores = emp_data['score'].values
            
#             # Calculate consistency metrics
#             score_variance = np.var(scores)
#             score_std = np.std(scores)
            
#             # Trend analysis (simple linear trend)
#             x = np.arange(len(scores))
#             trend_coeff = np.polyfit(x, scores, 1)[0] if len(scores) > 1 else 0
            
#             # Consistency classification
#             if score_std <= 0.5:
#                 consistency = 'High'
#             elif score_std <= 1.0:
#                 consistency = 'Medium'  
#             else:
#                 consistency = 'Low'
            
#             consistency_results.append({
#                 'employee': employee,
#                 'message_count': len(emp_data),
#                 'avg_score': emp_data['score'].mean(),
#                 'score_variance': score_variance,
#                 'score_std': score_std,
#                 'trend_coefficient': trend_coeff,
#                 'consistency_level': consistency,
#                 'date_span_days': (emp_data['date'].max() - emp_data['date'].min()).days
#             })
    
#     consistency_df = pd.DataFrame(consistency_results)
    
#     print(f"✅ Consistency analysis completed for {len(consistency_df)} employees")
    
#     return consistency_df

# def identify_top_performers_by_criteria(df, monthly_scores):
#     """
#     Identify top performers using multiple criteria
    
#     Args:
#         df (DataFrame): Main dataframe
#         monthly_scores (DataFrame): Monthly scores
        
#     Returns:
#         dict: Various top performer lists
#     """
#     print("⭐ Identifying top performers by various criteria...")
    
#     # Criteria 1: Highest average monthly score
#     avg_monthly_performance = monthly_scores.groupby('employee')['monthly_score'].mean().sort_values(ascending=False)
    
#     # Criteria 2: Most consistent positive performers
#     consistency_data = analyze_employee_consistency(df)
#     consistent_positive = consistency_data[
#         (consistency_data['avg_score'] > 0) & 
#         (consistency_data['consistency_level'] == 'High')
#     ].sort_values('avg_score', ascending=False)
    
#     # Criteria 3: Most improved over time
#     improved_employees = []
#     for employee in df['employee'].unique():
#         emp_monthly = monthly_scores[monthly_scores['employee'] == employee].copy()
#         if len(emp_monthly) >= 3:
#             emp_monthly = emp_monthly.sort_values('month_year')
#             # Simple trend: compare last 3 months avg vs first 3 months avg
#             if len(emp_monthly) >= 6:
#                 recent_avg = emp_monthly.tail(3)['monthly_score'].mean()
#                 early_avg = emp_monthly.head(3)['monthly_score'].mean()
#                 improvement = recent_avg - early_avg
                
#                 improved_employees.append({
#                     'employee': employee,
#                     'improvement_score': improvement,
#                     'early_avg': early_avg,
#                     'recent_avg': recent_avg
#                 })
    
#     improved_df = pd.DataFrame(improved_employees).sort_values('improvement_score', ascending=False)
    
#     return {
#         'highest_avg_monthly': avg_monthly_performance.head(5),
#         'consistent_positive': consistent_positive.head(5),
#         'most_improved': improved_df.head(5) if len(improved_df) > 0 else pd.DataFrame()
#     }

# def generate_employee_report_card(employee_name, df, monthly_scores):
#     """
#     Generate a detailed report card for a specific employee
    
#     Args:
#         employee_name (str): Employee to analyze
#         df (DataFrame): Main dataframe
#         monthly_scores (DataFrame): Monthly scores
        
#     Returns:
#         dict: Comprehensive employee report
#     """
#     emp_data = df[df['employee'] == employee_name].copy()
#     emp_monthly = monthly_scores[monthly_scores['employee'] == employee_name].copy()
    
#     if len(emp_data) == 0:
#         return None
    
#     # Calculate comprehensive statistics
#     report_card = {
#         'employee': employee_name,
#         'total_messages': len(emp_data),
#         'date_range': f"{emp_data['date'].min().date()} to {emp_data['date'].max().date()}",
#         'total_score': emp_data['score'].sum(),
#         'average_score': emp_data['score'].mean(),
#         'positive_messages': len(emp_data[emp_data['sentiment'] == 'Positive']),
#         'negative_messages': len(emp_data[emp_data['sentiment'] == 'Negative']),
#         'neutral_messages': len(emp_data[emp_data['sentiment'] == 'Neutral']),
#         'positive_ratio': len(emp_data[emp_data['sentiment'] == 'Positive']) / len(emp_data),
#         'negative_ratio': len(emp_data[emp_data['sentiment'] == 'Negative']) / len(emp_data),
#         'avg_message_length': emp_data['message'].str.len().mean(),
#         'active_months': len(emp_monthly),
#         'best_month': emp_monthly.loc[emp_monthly['monthly_score'].idxmax()] if len(emp_monthly) > 0 else None,
#         'worst_month': emp_monthly.loc[emp_monthly['monthly_score'].idxmin()] if len(emp_monthly) > 0 else None
#     }
    
#     return report_card

# def print_employee_report_card(report_card):
#     """Print formatted employee report card"""
#     if report_card is None:
#         print("Employee not found!")
#         return
    
#     print(f"\n📝 EMPLOYEE REPORT CARD: {report_card['employee'].upper()}")
#     print("=" * 50)
#     print(f"📊 Overall Performance:")
#     print(f"  • Total Messages: {report_card['total





import pandas as pd
import numpy as np

def generate_monthly_rankings(monthly_scores):
    """
    Generate top 3 positive and negative employees for each month
    
    Args:
        monthly_scores (DataFrame): Monthly aggregated scores
        
    Returns:
        dict: Monthly rankings organized by month
    """
    print("🏆 Generating monthly employee rankings...")
    
    rankings = {}
    
    for month in monthly_scores['month_year'].unique():
        month_data = monthly_scores[monthly_scores['month_year'] == month].copy()
        
        # Sort by score (descending) then by name (ascending)
        month_data_sorted = month_data.sort_values(['monthly_score', 'employee'], 
                                                  ascending=[False, True])
        
        # Top 3 positive (highest scores)
        top_positive = month_data_sorted.head(3)
        
        # Top 3 negative (lowest scores)  
        top_negative = month_data_sorted.tail(3)
        
        rankings[month] = {
            'top_positive': top_positive,
            'top_negative': top_negative,
            'month_stats': {
                'total_employees': len(month_data),
                'avg_score': month_data['monthly_score'].mean(),
                'max_score': month_data['monthly_score'].max(),
                'min_score': month_data['monthly_score'].min()
            }
        }
    
    return rankings

def print_monthly_rankings(rankings):
    """
    Print formatted monthly rankings
    
    Args:
        rankings (dict): Monthly rankings dictionary
    """
    print("\n🏆 MONTHLY EMPLOYEE RANKINGS")
    print("=" * 60)
    
    for month, ranking in rankings.items():
        print(f"\n📅 {month}:")
        print(f"   📊 Month Statistics:")
        stats = ranking['month_stats']
        print(f"     • Total Employees: {stats['total_employees']}")
        print(f"     • Average Score: {stats['avg_score']:.2f}")
        print(f"     • Score Range: {stats['min_score']} to {stats['max_score']}")
        
        print("   🥇 Top 3 Positive Employees:")
        for i, (_, row) in enumerate(ranking['top_positive'].iterrows(), 1):
            print(f"     {i}. {row['employee']} (Score: {row['monthly_score']})")
        
        print("   🔴 Top 3 Negative Employees:")
        negative_sorted = ranking['top_negative'].sort_values('monthly_score', ascending=True)
        for i, (_, row) in enumerate(negative_sorted.iterrows(), 1):
            print(f"     {i}. {row['employee']} (Score: {row['monthly_score']})")

def calculate_overall_rankings(df):
    """
    Calculate overall employee rankings across all time periods
    
    Args:
        df (DataFrame): Main dataframe with sentiment scores
        
    Returns:
        dict: Overall ranking results
    """
    print("📈 Calculating overall employee rankings...")
    
    # Calculate comprehensive employee statistics
    employee_stats = df.groupby('employee').agg({
        'score': ['sum', 'mean', 'count', 'std'],
        'sentiment': [
            lambda x: (x == 'Positive').sum(),
            lambda x: (x == 'Negative').sum(),
            lambda x: (x == 'Neutral').sum()
        ],
        'message': ['count'],
        'date': ['min', 'max']
    }).round(3)
    
    # Flatten column names
    employee_stats.columns = [
        'total_score', 'avg_score', 'score_count', 'score_std',
        'positive_count', 'negative_count', 'neutral_count',
        'message_count', 'first_message', 'last_message'
    ]
    
    employee_stats = employee_stats.reset_index()
    
    # Calculate additional metrics
    employee_stats['positive_ratio'] = employee_stats['positive_count'] / employee_stats['message_count']
    employee_stats['negative_ratio'] = employee_stats['negative_count'] / employee_stats['message_count']
    employee_stats['activity_span_days'] = (employee_stats['last_message'] - employee_stats['first_message']).dt.days
    
    # Overall rankings
    overall_positive = employee_stats.sort_values(['total_score', 'employee'], ascending=[False, True]).head(10)
    overall_negative = employee_stats.sort_values(['total_score', 'employee'], ascending=[True, True]).head(10)
    most_active = employee_stats.sort_values(['message_count', 'employee'], ascending=[False, True]).head(10)
    
    return {
        'employee_stats': employee_stats,
        'top_positive': overall_positive,
        'top_negative': overall_negative,
        'most_active': most_active
    }

def print_overall_rankings(ranking_results):
    """
    Print formatted overall rankings
    
    Args:
        ranking_results (dict): Results from calculate_overall_rankings
    """
    print("\n🌟 OVERALL EMPLOYEE PERFORMANCE RANKINGS")
    print("=" * 60)
    
    print("\n🥇 TOP 10 POSITIVE PERFORMERS (Total Score):")
    for i, (_, row) in enumerate(ranking_results['top_positive'].iterrows(), 1):
        print(f"  {i:2d}. {row['employee']:20s} | Score: {row['total_score']:4.0f} | Messages: {row['message_count']:3.0f} | Pos%: {row['positive_ratio']:.1%}")
    
    print("\n🔴 TOP 10 NEGATIVE PERFORMERS (Total Score):")
    for i, (_, row) in enumerate(ranking_results['top_negative'].iterrows(), 1):
        print(f"  {i:2d}. {row['employee']:20s} | Score: {row['total_score']:4.0f} | Messages: {row['message_count']:3.0f} | Neg%: {row['negative_ratio']:.1%}")
    
    print("\n📊 TOP 10 MOST ACTIVE EMPLOYEES:")
    for i, (_, row) in enumerate(ranking_results['most_active'].iterrows(), 1):
        print(f"  {i:2d}. {row['employee']:20s} | Messages: {row['message_count']:3.0f} | Avg Score: {row['avg_score']:5.2f} | Active Days: {row['activity_span_days']:3.0f}")

def analyze_employee_consistency(df):
    """
    Analyze consistency of employee sentiment over time
    
    Args:
        df (DataFrame): Main dataframe with sentiment data
        
    Returns:
        DataFrame: Consistency analysis results
    """
    print("📊 Analyzing employee sentiment consistency...")
    
    consistency_results = []
    
    for employee in df['employee'].unique():
        emp_data = df[df['employee'] == employee].copy()
        emp_data = emp_data.sort_values('date')
        
        if len(emp_data) >= 3:  # Need at least 3 messages for consistency analysis
            scores = emp_data['score'].values
            
            # Calculate consistency metrics
            score_variance = np.var(scores)
            score_std = np.std(scores)
            
            # Trend analysis (simple linear trend)
            x = np.arange(len(scores))
            trend_coeff = np.polyfit(x, scores, 1)[0] if len(scores) > 1 else 0
            
            # Consistency classification
            if score_std <= 0.5:
                consistency = 'High'
            elif score_std <= 1.0:
                consistency = 'Medium'  
            else:
                consistency = 'Low'
            
            consistency_results.append({
                'employee': employee,
                'message_count': len(emp_data),
                'avg_score': emp_data['score'].mean(),
                'score_variance': score_variance,
                'score_std': score_std,
                'trend_coefficient': trend_coeff,
                'consistency_level': consistency,
                'date_span_days': (emp_data['date'].max() - emp_data['date'].min()).days
            })
    
    consistency_df = pd.DataFrame(consistency_results)
    
    print(f"✅ Consistency analysis completed for {len(consistency_df)} employees")
    
    return consistency_df

def identify_top_performers_by_criteria(df, monthly_scores):
    """
    Identify top performers using multiple criteria
    
    Args:
        df (DataFrame): Main dataframe
        monthly_scores (DataFrame): Monthly scores
        
    Returns:
        dict: Various top performer lists
    """
    print("⭐ Identifying top performers by various criteria...")
    
    # Criteria 1: Highest average monthly score
    avg_monthly_performance = monthly_scores.groupby('employee')['monthly_score'].mean().sort_values(ascending=False)
    
    # Criteria 2: Most consistent positive performers
    consistency_data = analyze_employee_consistency(df)
    consistent_positive = consistency_data[
        (consistency_data['avg_score'] > 0) & 
        (consistency_data['consistency_level'] == 'High')
    ].sort_values('avg_score', ascending=False)
    
    # Criteria 3: Most improved over time
    improved_employees = []
    for employee in df['employee'].unique():
        emp_monthly = monthly_scores[monthly_scores['employee'] == employee].copy()
        if len(emp_monthly) >= 3:
            emp_monthly = emp_monthly.sort_values('month_year')
            # Simple trend: compare last 3 months avg vs first 3 months avg
            if len(emp_monthly) >= 6:
                recent_avg = emp_monthly.tail(3)['monthly_score'].mean()
                early_avg = emp_monthly.head(3)['monthly_score'].mean()
                improvement = recent_avg - early_avg
                
                improved_employees.append({
                    'employee': employee,
                    'improvement_score': improvement,
                    'early_avg': early_avg,
                    'recent_avg': recent_avg
                })
    
    improved_df = pd.DataFrame(improved_employees).sort_values('improvement_score', ascending=False)
    
    return {
        'highest_avg_monthly': avg_monthly_performance.head(5),
        'consistent_positive': consistent_positive.head(5),
        'most_improved': improved_df.head(5) if len(improved_df) > 0 else pd.DataFrame()
    }

def generate_employee_report_card(employee_name, df, monthly_scores):
    """
    Generate a detailed report card for a specific employee
    
    Args:
        employee_name (str): Employee to analyze
        df (DataFrame): Main dataframe
        monthly_scores (DataFrame): Monthly scores
        
    Returns:
        dict: Comprehensive employee report
    """
    emp_data = df[df['employee'] == employee_name].copy()
    emp_monthly = monthly_scores[monthly_scores['employee'] == employee_name].copy()
    
    if len(emp_data) == 0:
        return None
    
    # Calculate comprehensive statistics
    report_card = {
        'employee': employee_name,
        'total_messages': len(emp_data),
        'date_range': f"{emp_data['date'].min().date()} to {emp_data['date'].max().date()}",
        'total_score': emp_data['score'].sum(),
        'average_score': emp_data['score'].mean(),
        'positive_messages': len(emp_data[emp_data['sentiment'] == 'Positive']),
        'negative_messages': len(emp_data[emp_data['sentiment'] == 'Negative']),
        'neutral_messages': len(emp_data[emp_data['sentiment'] == 'Neutral']),
        'positive_ratio': len(emp_data[emp_data['sentiment'] == 'Positive']) / len(emp_data),
        'negative_ratio': len(emp_data[emp_data['sentiment'] == 'Negative']) / len(emp_data),
        'avg_message_length': emp_data['message'].str.len().mean(),
        'active_months': len(emp_monthly),
        'best_month': emp_monthly.loc[emp_monthly['monthly_score'].idxmax()] if len(emp_monthly) > 0 else None,
        'worst_month': emp_monthly.loc[emp_monthly['monthly_score'].idxmin()] if len(emp_monthly) > 0 else None
    }
    
    return report_card

def print_employee_report_card(report_card):
    """
    Print formatted employee report card
    
    Args:
        report_card (dict): Employee report card data
    """
    if report_card is None:
        print("Employee not found!")
        return
    
    print(f"\n📝 EMPLOYEE REPORT CARD: {report_card['employee'].upper()}")
    print("=" * 50)
    print(f"📊 Overall Performance:")
    print(f"  • Total Messages: {report_card['total_messages']}")
    print(f"  • Active Period: {report_card['date_range']}")
    print(f"  • Total Score: {report_card['total_score']:.2f}")
    print(f"  • Average Score: {report_card['average_score']:.2f}")
    print(f"  • Average Message Length: {report_card['avg_message_length']:.0f} characters")
    
    print(f"\n📈 Sentiment Analysis:")
    print(f"  • Positive Messages: {report_card['positive_messages']} ({report_card['positive_ratio']:.1%})")
    print(f"  • Negative Messages: {report_card['negative_messages']} ({report_card['negative_ratio']:.1%})")
    print(f"  • Neutral Messages: {report_card['neutral_messages']}")
    
    print(f"\n📅 Monthly Performance:")
    print(f"  • Active Months: {report_card['active_months']}")
    if report_card['best_month'] is not None:
        print(f"  • Best Month: {report_card['best_month']['month_year']} (Score: {report_card['best_month']['monthly_score']:.2f})")
    if report_card['worst_month'] is not None:
        print(f"  • Worst Month: {report_card['worst_month']['month_year']} (Score: {report_card['worst_month']['monthly_score']:.2f})")