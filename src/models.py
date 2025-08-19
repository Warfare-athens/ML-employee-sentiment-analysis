import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

def prepare_modeling_data(df, monthly_scores):
    """
    Prepare features for machine learning model
    
    Args:
        df (DataFrame): Main dataframe with messages
        monthly_scores (DataFrame): Monthly aggregated scores
        
    Returns:
        DataFrame: Feature matrix ready for modeling
    """
    print("🔧 Preparing modeling data...")
    
    features = []
    
    for _, row in monthly_scores.iterrows():
        employee = row['employee']
        month_year = row['month_year']
        score = row['monthly_score']
        
        # Get messages for this employee-month
        emp_month_msgs = df[
            (df['employee'] == employee) & 
            (df['month_year'] == month_year)
        ]
        
        if len(emp_month_msgs) > 0:
            # Feature engineering
            feature_row = {
                'employee': employee,
                'month_year': month_year,
                'monthly_score': score,
                'message_count': len(emp_month_msgs),
                'avg_message_length': emp_month_msgs['message'].str.len().mean(),
                'positive_count': len(emp_month_msgs[emp_month_msgs['sentiment'] == 'Positive']),
                'negative_count': len(emp_month_msgs[emp_month_msgs['sentiment'] == 'Negative']),
                'neutral_count': len(emp_month_msgs[emp_month_msgs['sentiment'] == 'Neutral']),
                'total_word_count': emp_month_msgs['message'].str.split().str.len().sum(),
                'avg_words_per_message': emp_month_msgs['message'].str.split().str.len().mean(),
                'max_message_length': emp_month_msgs['message'].str.len().max(),
                'min_message_length': emp_month_msgs['message'].str.len().min(),
                'sentiment_variance': emp_month_msgs['score'].var() if len(emp_month_msgs) > 1 else 0
            }
            
            features.append(feature_row)
    
    modeling_df = pd.DataFrame(features)
    print(f"✅ Modeling dataset prepared with {len(modeling_df)} samples")
    
    return modeling_df

def train_linear_regression_model(modeling_data, target_col='monthly_score', test_size=0.3, random_state=42):
    """
    Train and evaluate a linear regression model
    
    Args:
        modeling_data (DataFrame): Feature matrix
        target_col (str): Target column name
        test_size (float): Proportion of test data
        random_state (int): Random seed for reproducibility
        
    Returns:
        dict: Model results including trained model, predictions, and metrics
    """
    print("🤖 Training linear regression model...")
    
    # Define features (exclude non-numeric columns)
    feature_columns = [
        'message_count', 'avg_message_length', 'positive_count', 
        'negative_count', 'neutral_count', 'total_word_count', 
        'avg_words_per_message', 'max_message_length', 'min_message_length',
        'sentiment_variance'
    ]
    
    # Prepare feature matrix and target
    X = modeling_data[feature_columns].fillna(0)
    y = modeling_data[target_col]
    
    print(f"Features used: {len(feature_columns)}")
    print(f"Feature matrix shape: {X.shape}")
    print(f"Target vector shape: {y.shape}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Make predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Calculate metrics
    train_mse = mean_squared_error(y_train, y_pred_train)
    test_mse = mean_squared_error(y_test, y_pred_test)
    train_r2 = r2_score(y_train, y_pred_train)
    test_r2 = r2_score(y_test, y_pred_test)
    test_mae = mean_absolute_error(y_test, y_pred_test)
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': feature_columns,
        'coefficient': model.coef_,
        'abs_coefficient': np.abs(model.coef_)
    }).sort_values('abs_coefficient', ascending=False)
    
    # Print results
    print(f"\n📊 MODEL PERFORMANCE METRICS:")
    print(f"  Training R²: {train_r2:.4f}")
    print(f"  Test R²: {test_r2:.4f}")
    print(f"  Test MSE: {test_mse:.4f}")
    print(f"  Test MAE: {test_mae:.4f}")
    
    # Check for overfitting
    if train_r2 - test_r2 > 0.1:
        print(f"  ⚠️ Potential overfitting detected (train R² - test R² = {train_r2 - test_r2:.3f})")
    else:
        print(f"  ✅ Good model generalization")
    
    return {
        'model': model,
        'X_train': X_train,
        'X_test': X_test,
        'y_train': y_train,
        'y_test': y_test,
        'y_pred_train': y_pred_train,
        'y_pred_test': y_pred_test,
        'train_mse': train_mse,
        'test_mse': test_mse,
        'train_r2': train_r2,
        'test_r2': test_r2,
        'test_mae': test_mae,
        'feature_importance': feature_importance,
        'feature_columns': feature_columns
    }

def interpret_model_results(model_results):
    """
    Provide interpretation of model results
    
    Args:
        model_results (dict): Results from train_linear_regression_model
    """
    print(f"\n🔍 MODEL INTERPRETATION:")
    print("-" * 40)
    
    feature_importance = model_results['feature_importance']
    
    print("Top 5 Most Important Features:")
    for i, (_, row) in enumerate(feature_importance.head(5).iterrows(), 1):
        direction = "increases" if row['coefficient'] > 0 else "decreases"
        print(f"  {i}. {row['feature']}: {row['coefficient']:.3f}")
        print(f"     → When this feature increases, sentiment score {direction}")
    
    # Model performance interpretation
    r2 = model_results['test_r2']
    if r2 > 0.7:
        performance = "Excellent"
    elif r2 > 0.5:
        performance = "Good"
    elif r2 > 0.3:
        performance = "Moderate"
    else:
        performance = "Poor"
    
    print(f"\nModel Performance: {performance} (R² = {r2:.3f})")
    
    if r2 < 0.5:
        print("💡 Suggestions for improvement:")
        print("  - Collect more data")
        print("  - Engineer additional features")
        print("  - Try different algorithms (Random Forest, SVM)")
        print("  - Consider time-series specific models")

def make_predictions(model_results, new_data):
    """
    Make predictions on new data
    
    Args:
        model_results (dict): Trained model results
        new_data (DataFrame): New data for prediction
        
    Returns:
        numpy.array: Predictions
    """
    model = model_results['model']
    feature_columns = model_results['feature_columns']
    
    # Prepare features
    X_new = new_data[feature_columns].fillna(0)
    
    # Make predictions
    predictions = model.predict(X_new)
    
    return predictions

def cross_validate_model(modeling_data, cv_folds=5):
    """
    Perform cross-validation on the model
    
    Args:
        modeling_data (DataFrame): Feature matrix
        cv_folds (int): Number of cross-validation folds
        
    Returns:
        dict: Cross-validation results
    """
    from sklearn.model_selection import cross_val_score
    
    print(f"🔄 Performing {cv_folds}-fold cross-validation...")
    
    feature_columns = [
        'message_count', 'avg_message_length', 'positive_count', 
        'negative_count', 'neutral_count', 'total_word_count', 
        'avg_words_per_message', 'max_message_length', 'min_message_length',
        'sentiment_variance'
    ]
    
    X = modeling_data[feature_columns].fillna(0)
    y = modeling_data['monthly_score']
    
    # Perform cross-validation
    cv_scores = cross_val_score(LinearRegression(), X, y, cv=cv_folds, scoring='r2')
    
    results = {
        'cv_scores': cv_scores,
        'mean_cv_score': cv_scores.mean(),
        'std_cv_score': cv_scores.std()
    }
    
    print(f"Cross-validation R² scores: {cv_scores}")
    print(f"Mean CV R²: {results['mean_cv_score']:.4f} (±{results['std_cv_score']:.4f})")
    
    return results