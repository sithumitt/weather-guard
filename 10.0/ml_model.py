import os
import json
from datetime import datetime, timedelta
import random

class MarketPredictor:
    def __init__(self):
        self.data_file = 'market_data.json'
        self.model_file = 'market_models.json'
        
    def load_data(self):
        """Load existing market data from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        else:
            return []
    
    def save_data(self, data):
        """Save market data to JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_user_data(self, user_id, market_price, harvest_amount, total_cost, total_revenue, net_profit):
        """Add new user data to the dataset."""
        data = self.load_data()
        
        new_row = {
            'user_id': user_id,
            'market_price': market_price,
            'harvest_amount': harvest_amount,
            'total_cost': total_cost,
            'total_revenue': total_revenue,
            'net_profit': net_profit,
            'timestamp': datetime.now().isoformat()
        }
        
        data.append(new_row)
        self.save_data(data)
        return data
    
    def clear_user_data(self, user_id):
        """Clear all data for a specific user from the ML model."""
        data = self.load_data()
        # Remove all entries for the specified user
        data = [item for item in data if item['user_id'] != user_id]
        self.save_data(data)
    
    def predict_future_prices(self, periods=12):
        """Predict future market prices for the next N periods using simple trend analysis."""
        data = self.load_data()
        
        if len(data) < 2:
            return None, "Insufficient data for prediction. Need at least 2 data points."
        
        try:
            # Calculate average price and trend
            prices = [item['market_price'] for item in data]
            avg_price = sum(prices) / len(prices)
            
            # Simple trend calculation
            if len(prices) >= 2:
                trend = (prices[-1] - prices[0]) / len(prices)
            else:
                trend = 0
            
            # Generate future predictions
            future_predictions = []
            current_date = datetime.now()
            
            for i in range(1, periods + 1):
                future_date = current_date + timedelta(days=i*30)  # Monthly predictions
                
                # Simple prediction: average + trend + some randomness
                base_prediction = avg_price + (trend * i)
                # Add some realistic variation (±10%)
                variation = random.uniform(-0.1, 0.1)
                predicted_price = base_prediction * (1 + variation)
                
                future_predictions.append({
                    'date': future_date.strftime('%Y-%m-%d'),
                    'predicted_price': max(0, predicted_price)  # Ensure non-negative
                })
            
            return future_predictions, None
            
        except Exception as e:
            return None, f"Error generating predictions: {str(e)}"
    
    def predict_future_profits(self, periods=12):
        """Predict future profits for the next N periods using simple trend analysis."""
        data = self.load_data()
        
        if len(data) < 2:
            return None, "Insufficient data for prediction. Need at least 2 data points."
        
        try:
            # Calculate average profit and trend
            profits = [item['net_profit'] for item in data]
            avg_profit = sum(profits) / len(profits)
            
            # Simple trend calculation
            if len(profits) >= 2:
                trend = (profits[-1] - profits[0]) / len(profits)
            else:
                trend = 0
            
            # Generate future predictions
            future_predictions = []
            current_date = datetime.now()
            
            for i in range(1, periods + 1):
                future_date = current_date + timedelta(days=i*30)  # Monthly predictions
                
                # Simple prediction: average + trend + some randomness
                base_prediction = avg_profit + (trend * i)
                # Add some realistic variation (±15%)
                variation = random.uniform(-0.15, 0.15)
                predicted_profit = base_prediction * (1 + variation)
                
                future_predictions.append({
                    'date': future_date.strftime('%Y-%m-%d'),
                    'predicted_profit': predicted_profit
                })
            
            return future_predictions, None
            
        except Exception as e:
            return None, f"Error generating predictions: {str(e)}"
    
    def get_model_stats(self, user_id=None):
        """Get statistics about the data. If user_id is provided, only show stats for that user."""
        data = self.load_data()
        
        # If user_id is provided, filter data for that user only
        if user_id is not None:
            data = [item for item in data if item['user_id'] == user_id]
        
        if len(data) == 0:
            return {
                'total_data_points': 0,
                'model_trained': False,
                'message': 'No data available',
                'avg_market_price': 0,
                'avg_profit': 0,
                'total_users': 1 if user_id is not None else 0
            }
        
        try:
            prices = [item['market_price'] for item in data]
            profits = [item['net_profit'] for item in data]
            user_ids = list(set([item['user_id'] for item in data]))
            
            stats = {
                'total_data_points': len(data),
                'model_trained': len(data) >= 2,
                'avg_market_price': sum(prices) / len(prices) if prices else 0,
                'avg_profit': sum(profits) / len(profits) if profits else 0,
                'total_users': len(user_ids),
                'date_range': {
                    'start': min([item['timestamp'] for item in data]),
                    'end': max([item['timestamp'] for item in data])
                }
            }
            
            return stats
            
        except Exception as e:
            return {
                'total_data_points': len(data),
                'model_trained': False,
                'message': f'Error calculating stats: {str(e)}',
                'avg_market_price': 0,
                'avg_profit': 0,
                'total_users': 1 if user_id is not None else 0
            }

# Global instance
market_predictor = MarketPredictor()
