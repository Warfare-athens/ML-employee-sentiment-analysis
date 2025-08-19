import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set up plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def create_eda_visualizations(df, save_path='visualizations/'):
    """
    Create comprehensive EDA visualizations
    
    Args:
        df (DataFrame): Input dataframe with sentiment analysis
        save_path (str): Path to save visualizations
    """
    print("📊 Creating EDA visualizations...")
    
    # Calculate derived data for plotting
    sentiment_counts = df['sentiment'].value_counts()
    employee_activity = df['employee'].value_counts()
    monthly_activity = df.groupby('month_year').size()
    
    # Create main EDA plot
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Employee Sentiment Analysis - Exploratory Data Analysis', fontsize=16, fontweight='bold')
    
    # Plot 1: Sentiment Distribution
    sentiment_counts.plot(kind='bar', ax=axes[0,0], color=['#2E8B57', '#DC143C', '#4682B4'])
    axes[0,0].set_title('Overall Sentiment Distribution', fontweight='bold')
    axes[0,0].set_ylabel('Count')
    axes[0,0].tick_params(axis='x', rotation=45)
    
    # Add value labels on bars
    for i, v in enumerate(sentiment_counts.values):
        axes[0,0].text(i, v + 0.1, str(v), ha='center', va='bottom', fontweight='bold')
    
    # Plot 2: Monthly Message Volume
    monthly_activity.plot(kind='line', ax=axes[0,1], marker='o', linewidth=2, markersize=6)
    axes[0,1].set_title('Monthly Message Volume Over Time', fontweight='bold')
    axes[0,1].set_ylabel('Number of Messages')
    axes[0,1].tick_params(axis='x', rotation=45)
    axes[0,1].grid(True, alpha=0.3)
    
    # Plot 3: Top Employees by Message Count
    top_employees = employee_activity.head(10)
    top_employees.plot(kind='barh', ax=axes[1,0], color='#FF6B6B')
    axes[1,0].set_title('Top 10 Most Active Employees', fontweight='bold')
    axes[1,0].set_xlabel('Number of Messages')
    
    # Plot 4: Sentiment by Month (Stacked)
    monthly_sentiment = pd.crosstab(df['month_year'], df['sentiment'])
    monthly_sentiment.plot(kind='bar', stacked=True, ax=axes[1,1], 
                          color=['#2E8B57', '#DC143C', '#4682B4'])
    axes[1,1].set_title('Sentiment Distribution by Month', fontweight='bold')
    axes[1,1].set_ylabel('Count')
    axes[1,1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(f'{save_path}eda_overview.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Create additional detailed visualizations
    create_sentiment_heatmap(df, save_path)
    create_employee_performance_chart(df, save_path)

def create_sentiment_heatmap(df, save_path='visualizations/'):
    """Create sentiment heatmap by employee and month"""
    
    # Prepare data for heatmap
    heatmap_data = pd.crosstab(df['employee'], df['month_year'], df['score'], aggfunc='sum', fill_value=0)
    
    if heatmap_data.shape[0] > 0 and heatmap_data.shape[1] > 0:
        plt.figure(figsize=(14, 8))
        sns.heatmap(heatmap_data, annot=True, cmap='RdYlGn', center=0, 
                    fmt='g', cbar_kws={'label': 'Monthly Sentiment Score'})
        plt.title('Employee Sentiment Heatmap by Month', fontsize=16, fontweight='bold')
        plt.xlabel('Month-Year', fontweight='bold')
        plt.ylabel('Employee', fontweight='bold')
        plt.xticks(rotation=45)
        plt.yticks(rotation=0)
        plt.tight_layout()
        plt.savefig(f'{save_path}sentiment_heatmap.png', dpi=300, bbox_inches='tight')
        plt.show()

def create_employee_performance_chart(df, save_path='visualizations/'):
    """Create detailed employee performance visualization"""
    
    # Calculate overall employee statistics
    emp_stats = df.groupby('employee').agg({
        'score': ['sum', 'mean', 'count'],
        'sentiment': lambda x: (x == 'Positive').sum(),
        'message': 'count'
    }).round(2)
    
    # Flatten column names
    emp_stats.columns = ['total_score', 'avg_score', 'score_count', 'positive_count', 'message_count']
    emp_stats = emp_stats.reset_index()
    
    # Create performance visualization
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Employee Performance Analysis', fontsize=16, fontweight='bold')
    
    # Plot 1: Total Score by Employee
    emp_stats_sorted = emp_stats.sort_values('total_score', ascending=True)
    colors = ['red' if score < 0 else 'green' if score > 0 else 'gray' for score in emp_stats_sorted['total_score']]
    emp_stats_sorted.plot(x='employee', y='total_score', kind='barh', ax=axes[0,0], color=colors, legend=False)
    axes[0,0].set_title('Total Sentiment Score by Employee')
    axes[0,0].set_xlabel('Total Sentiment Score')
    axes[0,0].axvline(x=0, color='black', linestyle='-', alpha=0.5)
    
    # Plot 2: Average Score vs Message Count
    scatter = axes[0,1].scatter(emp_stats['message_count'], emp_stats['avg_score'], 
                               s=100, alpha=0.7, c=emp_stats['total_score'], cmap='RdYlGn')
    axes[0,1].set_xlabel('Number of Messages')
    axes[0,1].set_ylabel('Average Sentiment Score')
    axes[0,1].set_title('Message Volume vs Average Sentiment')
    axes[0,1].axhline(y=0, color='black', linestyle='--', alpha=0.5)
    plt.colorbar(scatter, ax=axes[0,1], label='Total Score')
    
    # Plot 3: Positive Message Distribution
    emp_stats.sort_values('positive_count', ascending=True).plot(
        x='employee', y='positive_count', kind='barh', ax=axes[1,0], color='green', alpha=0.7)
    axes[1,0].set_title('Positive Messages by Employee')
    axes[1,0].set_xlabel('Number of Positive Messages')
    
    # Plot 4: Score Distribution
    axes[1,1].hist(emp_stats['total_score'], bins=10, alpha=0.7, color='skyblue', edgecolor='black')
    axes[1,1].set_title('Distribution of Total Employee Scores')
    axes[1,1].set_xlabel('Total Sentiment Score')
    axes[1,1].set_ylabel('Number of Employees')
    axes[1,1].axvline(x=0, color='red', linestyle='--', alpha=0.7, label='Neutral Line')
    axes[1,1].legend()
    
    plt.tight_layout()
    plt.savefig(f'{save_path}employee_performance.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_ranking_visualization(rankings, save_path='visualizations/'):
    """
    Create visualization for monthly employee rankings
    
    Args:
        rankings (dict): Monthly rankings dictionary
        save_path (str): Path to save visualizations
    """
    print("🏆 Creating ranking visualizations...")
    
    # Prepare data for visualization
    positive_ranks = []
    negative_ranks = []
    
    for month, ranking in rankings.items():
        for i, (_, row) in enumerate(ranking['top_positive'].iterrows()):
            positive_ranks.append({
                'month': str(month),
                'employee': row['employee'],
                'score': row['monthly_score'],
                'rank': i + 1
            })
        
        negative_sorted = ranking['top_negative'].sort_values('monthly_score', ascending=True)
        for i, (_, row) in enumerate(negative_sorted.iterrows()):
            negative_ranks.append({
                'month': str(month),
                'employee': row['employee'],
                'score': row['monthly_score'],
                'rank': i + 1
            })
    
    # Create ranking plots if we have data
    if positive_ranks or negative_ranks:
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        fig.suptitle('Monthly Employee Rankings', fontsize=16, fontweight='bold')
        
        if positive_ranks:
            pos_df = pd.DataFrame(positive_ranks)
            pivot_pos = pos_df.pivot(index='employee', columns='month', values='score')
            sns.heatmap(pivot_pos, annot=True, cmap='Greens', ax=axes[0], fmt='g')
            axes[0].set_title('Top Positive Employees by Month')
        
        if negative_ranks:
            neg_df = pd.DataFrame(negative_ranks)
            pivot_neg = neg_df.pivot(index='employee', columns='month', values='score')
            sns.heatmap(pivot_neg, annot=True, cmap='Reds_r', ax=axes[1], fmt='g')
            axes[1].set_title('Top Negative Employees by Month')
        
        plt.tight_layout()
        plt.savefig(f'{save_path}monthly_rankings.png', dpi=300, bbox_inches='tight')
        plt.show()

def create_model_performance_plots(y_test, y_pred, feature_importance, r2, save_path='visualizations/'):
    """
    Create model performance visualization
    
    Args:
        y_test: Actual values
        y_pred: Predicted values  
        feature_importance: Feature importance dataframe
        r2: R-squared score
        save_path: Path to save plots
    """
    print("🤖 Creating model performance visualizations...")
    
    plt.figure(figsize=(15, 5))
    
    # Plot 1: Actual vs Predicted
    plt.subplot(1, 3, 1)
    plt.scatter(y_test, y_pred, alpha=0.7, color='blue')
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
    plt.xlabel('Actual Sentiment Score')
    plt.ylabel('Predicted Sentiment Score')
    plt.title(f'Actual vs Predicted\nR² = {r2:.3f}')
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Residuals
    plt.subplot(1, 3, 2)
    residuals = y_test - y_pred
    plt.scatter(y_pred, residuals, alpha=0.7, color='green')
    plt.axhline(y=0, color='red', linestyle='--')
    plt.xlabel('Predicted Sentiment Score')
    plt.ylabel('Residuals')
    plt.title('Residual Plot')
    plt.grid(True, alpha=0.3)
    
    # Plot 3: Feature Importance
    plt.subplot(1, 3, 3)
    feature_importance_sorted = feature_importance.sort_values('abs_coefficient', ascending=True)
    colors = ['red' if coef < 0 else 'green' for coef in feature_importance_sorted['coefficient']]
    plt.barh(range(len(feature_importance_sorted)), feature_importance_sorted['coefficient'], color=colors)
    plt.yticks(range(len(feature_importance_sorted)), feature_importance_sorted['feature'])
    plt.xlabel('Coefficient Value')
    plt.title('Feature Importance')
    plt.axvline(x=0, color='black', linestyle='-', alpha=0.5)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'{save_path}model_performance.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_summary_dashboard(df, monthly_scores, flight_risks, save_path='visualizations/'):
    """
    Create a comprehensive summary dashboard
    
    Args:
        df: Main dataframe
        monthly_scores: Monthly scores dataframe
        flight_risks: List of flight risk employees
        save_path: Path to save visualizations
    """
    print("📈 Creating summary dashboard...")
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Employee Sentiment Analysis - Executive Summary Dashboard', fontsize=18, fontweight='bold')
    
    # Plot 1: Overall Sentiment Pie Chart
    sentiment_counts = df['sentiment'].value_counts()
    colors = ['#2E8B57', '#DC143C', '#4682B4']  # Green, Red, Blue
    wedges, texts, autotexts = axes[0,0].pie(sentiment_counts.values, labels=sentiment_counts.index, 
                                            autopct='%1.1f%%', colors=colors, startangle=90)
    axes[0,0].set_title('Overall Sentiment Distribution', fontweight='bold')
    
    # Plot 2: Top Performers
    overall_scores = df.groupby('employee')['score'].sum().sort_values(ascending=False)
    top_5 = overall_scores.head(5)
    bottom_5 = overall_scores.tail(5)
    
    y_pos = np.arange(len(top_5))
    axes[0,1].barh(y_pos, top_5.values, color='green', alpha=0.7)
    axes[0,1].set_yticks(y_pos)
    axes[0,1].set_yticklabels(top_5.index)
    axes[0,1].set_xlabel('Total Sentiment Score')
    axes[0,1].set_title('Top 5 Positive Performers', fontweight='bold')
    axes[0,1].grid(True, alpha=0.3)
    
    # Plot 3: Monthly Score Trends
    monthly_avg = monthly_scores.groupby('month_year')['monthly_score'].mean()
    monthly_avg.plot(kind='line', ax=axes[0,2], marker='o', linewidth=3, markersize=8, color='purple')
    axes[0,2].set_title('Average Monthly Sentiment Trend', fontweight='bold')
    axes[0,2].set_ylabel('Average Monthly Score')
    axes[0,2].tick_params(axis='x', rotation=45)
    axes[0,2].axhline(y=0, color='red', linestyle='--', alpha=0.7)
    axes[0,2].grid(True, alpha=0.3)
    
    # Plot 4: Message Volume by Employee (Top 10)
    employee_activity = df['employee'].value_counts().head(10)
    employee_activity.plot(kind='bar', ax=axes[1,0], color='orange', alpha=0.7)
    axes[1,0].set_title('Message Volume - Top 10 Employees', fontweight='bold')
    axes[1,0].set_ylabel('Number of Messages')
    axes[1,0].tick_params(axis='x', rotation=45)
    
    # Plot 5: Score Distribution Histogram
    all_scores = monthly_scores['monthly_score']
    axes[1,1].hist(all_scores, bins=15, alpha=0.7, color='lightblue', edgecolor='black')
    axes[1,1].set_title('Distribution of Monthly Scores', fontweight='bold')
    axes[1,1].set_xlabel('Monthly Sentiment Score')
    axes[1,1].set_ylabel('Frequency')
    axes[1,1].axvline(x=0, color='red', linestyle='--', alpha=0.7, label='Neutral Line')
    axes[1,1].legend()
    
    # Plot 6: Flight Risk Summary
    if flight_risks:
        risk_data = pd.Series([1] * len(flight_risks), index=flight_risks)
        risk_data.plot(kind='bar', ax=axes[1,2], color='red', alpha=0.7)
        axes[1,2].set_title(f'Flight Risk Employees ({len(flight_risks)} total)', fontweight='bold')
        axes[1,2].set_ylabel('Risk Flag')
        axes[1,2].tick_params(axis='x', rotation=45)
    else:
        axes[1,2].text(0.5, 0.5, 'No Flight Risk\nEmployees Identified', 
                      ha='center', va='center', transform=axes[1,2].transAxes,
                      fontsize=14, fontweight='bold', 
                      bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen"))
        axes[1,2].set_title('Flight Risk Status', fontweight='bold')
        axes[1,2].set_xlim(0, 1)
        axes[1,2].set_ylim(0, 1)
        axes[1,2].set_xticks([])
        axes[1,2].set_yticks([])
    
    plt.tight_layout()
    plt.savefig(f'{save_path}summary_dashboard.png', dpi=300, bbox_inches='tight')
    plt.show()

def save_all_visualizations(df, monthly_scores, rankings, flight_risks, model_results, save_path='visualizations/'):
    """
    Generate and save all project visualizations
    
    Args:
        df: Main dataframe
        monthly_scores: Monthly scores dataframe  
        rankings: Monthly rankings dictionary
        flight_risks: List of flight risk employees
        model_results: Dictionary with model performance metrics
        save_path: Path to save visualizations
    """
    print("💾 Generating all visualizations...")
    
    # Create visualizations directory if it doesn't exist
    import os
    os.makedirs(save_path, exist_ok=True)
    
    # Generate all visualization types
    create_eda_visualizations(df, save_path)
    create_ranking_visualization(rankings, save_path)
    create_summary_dashboard(df, monthly_scores, flight_risks, save_path)
    
    # Model performance plots
    if model_results:
        create_model_performance_plots(
            model_results['y_test'], 
            model_results['y_pred'],
            model_results['feature_importance'],
            model_results['r2'],
            save_path
        )
    
    print(f"✅ All visualizations saved to {save_path}")

def print_visualization_summary(save_path='visualizations/'):
    """Print summary of generated visualizations"""
    print(f"\n📊 GENERATED VISUALIZATIONS:")
    print(f"  📁 Location: {save_path}")
    print(f"  📈 eda_overview.png - Main exploratory data analysis")
    print(f"  🔥 sentiment_heatmap.png - Employee sentiment by month")
    print(f"  🏆 employee_performance.png - Detailed performance analysis")
    print(f"  📊 monthly_rankings.png - Monthly top performers")
    print(f"  📋 summary_dashboard.png - Executive summary dashboard")
    print(f"  🤖 model_performance.png - ML model evaluation")