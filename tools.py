import xgboost as xgb
import pandas as pd

def get_forecast(store_nbr, month, day, day_of_week, year=2026):
    """
    This tool uses the XGBoost model to predict sales for a specific date and store.
    """
    try:
        # 1. Load the model you trained on Kaggle
        model = xgb.XGBRegressor()
        model.load_model("models/forecaster.json")
        
        # 2. Prepare the input in the exact format used during training
        # Note: We used [store_nbr, day_of_week, month, year, day] in your Kaggle cell
        input_data = pd.DataFrame([[store_nbr, day_of_week, month, year, day]], 
                                 columns=['store_nbr', 'day_of_week', 'month', 'year', 'day'])
        
        # 3. Make the prediction
        prediction = model.predict(input_data)[0]
        
        return f"The predicted sales for Store {store_nbr} on {year}-{month}-{day} is ${float(prediction):,.2f}"
    
    except Exception as e:
        return f"Error running the model: {str(e)}"
    # This dictionary is what main.py is looking for!
available_tools = {
    "get_forecast": get_forecast
}