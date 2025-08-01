import numpy as np
from sklearn.linear_model import LinearRegression
import pandas as pd
from datetime import datetime, timedelta
import random

class WeatherPredictor:
    def __init__(self):
        # در یک پروژه واقعی، ما داده‌های تاریخی را بارگیری و مدل را آموزش می‌دهیم
        # برای این مثال، یک مدل ساده رگرسیون خطی ایجاد می‌کنیم
        self.model = LinearRegression()
        self.is_trained = False
        
    def train(self, historical_data):
        """آموزش مدل با داده‌های تاریخی"""
        if len(historical_data) < 5:
            return False
            
        # استخراج ویژگی‌ها و هدف
        X = np.array([[
            data['temp'], 
            data['humidity'], 
            data['wind_speed'],
            data['pressure'],
            np.sin(2 * np.pi * data['hour'] / 24),  # زمان روز (ساعت)
            np.cos(2 * np.pi * data['hour'] / 24)
        ] for data in historical_data[:-1]])
        
        y = np.array([data['temp'] for data in historical_data[1:]])
        
        # آموزش مدل
        self.model.fit(X, y)
        self.is_trained = True
        return True
    
    def predict(self, current_data, days=5):
        """پیش‌بینی آب‌وهوا برای روزهای آینده"""
        if not self.is_trained:
            # اگر مدل آموزش ندیده است، از یک الگوریتم ساده استفاده می‌کنیم
            return self._simple_prediction(current_data, days)
        
        predictions = []
        last_prediction = current_data
        
        for i in range(days):
            # ایجاد ویژگی‌ها برای پیش‌بینی
            features = np.array([[
                last_prediction['temp'],
                last_prediction['humidity'],
                last_prediction['wind_speed'],
                last_prediction['pressure'],
                np.sin(2 * np.pi * 12 / 24),  # فرض می‌کنیم پیش‌بینی برای ظهر است
                np.cos(2 * np.pi * 12 / 24)
            ]])
            
            # پیش‌بینی دما
            predicted_temp = self.model.predict(features)[0]
            
            # پیش‌بینی سایر پارامترها (ساده‌سازی شده)
            date = (datetime.now() + timedelta(days=i+1)).strftime('%Y-%m-%d')
            
            predictions.append({
                'date': date,
                'temp': round(predicted_temp, 1),
                'temp_min': round(predicted_temp - random.uniform(2, 4), 1),
                'temp_max': round(predicted_temp + random.uniform(2, 4), 1),
                'humidity': min(100, max(0, last_prediction['humidity'] + random.randint(-5, 5))),
                'description': self._get_weather_description(predicted_temp),
                'icon': self._get_weather_icon(predicted_temp)
            })
            
            # به‌روزرسانی آخرین پیش‌بینی برای استفاده در پیش‌بینی بعدی
            last_prediction = {
                'temp': predicted_temp,
                'humidity': predictions[-1]['humidity'],
                'wind_speed': current_data['wind_speed'] + random.uniform(-1, 1),
                'pressure': current_data['pressure'] + random.uniform(-2, 2)
            }
            
        return predictions
    
    def _simple_prediction(self, current_data, days=5):
        """روش ساده برای پیش‌بینی وقتی داده کافی نداریم"""
        predictions = []
        
        # میانگین تغییرات دمایی روزانه
        avg_temp_change = random.uniform(-1, 1)
        
        for i in range(days):
            # تاریخ روز
            date = (datetime.now() + timedelta(days=i+1)).strftime('%Y-%m-%d')
            
            # پیش‌بینی دما با افزودن تغییرات تصادفی
            predicted_temp = current_data['temp'] + avg_temp_change * (i+1) + random.uniform(-2, 2)
            
            predictions.append({
                'date': date,
                'temp': round(predicted_temp, 1),
                'temp_min': round(predicted_temp - random.uniform(2, 4), 1),
                'temp_max': round(predicted_temp + random.uniform(2, 4), 1),
                'humidity': min(100, max(0, current_data['humidity'] + random.randint(-5 * (i+1), 5 * (i+1)))),
                'description': self._get_weather_description(predicted_temp),
                'icon': self._get_weather_icon(predicted_temp)
            })
            
        return predictions
    
    def _get_weather_description(self, temp):
        """تعیین توصیف آب‌وهوا بر اساس دما"""
        if temp < 0:
            return "برفی"
        elif temp < 10:
            return "ابری"
        elif temp < 20:
            return "نیمه ابری"
        elif temp < 30:
            return "صاف"
        else:
            return "آفتابی"
    
    def _get_weather_icon(self, temp):
        """تعیین آیکون آب‌وهوا بر اساس دما"""
        if temp < 0:
            return "13d"  # برف
        elif temp < 10:
            return "04d"  # ابری
        elif temp < 20:
            return "03d"  # نیمه ابری
        elif temp < 30:
            return "02d"  # کمی ابری
        else:
            return "01d"  # صاف
    
    def get_ai_insights(self, current_data, forecast_data):
        """ارائه تحلیل‌های هوشمند بر اساس داده‌های فعلی و پیش‌بینی"""
        # در یک پروژه واقعی، این تحلیل‌ها پیچیده‌تر خواهند بود
        
        # الگوهای آب‌وهوایی شناسایی شده
        patterns = []
        
        # بررسی تغییرات دما
        temp_changes = [day['temp'] - forecast_data[i-1]['temp'] if i > 0 else 0 for i, day in enumerate(forecast_data)]
        if any(change > 5 for change in temp_changes):
            patterns.append("افزایش قابل توجه دما در روزهای آینده")
        elif any(change < -5 for change in temp_changes):
            patterns.append("کاهش قابل توجه دما در روزهای آینده")
            
        # بررسی رطوبت
        avg_humidity = sum(day['humidity'] for day in forecast_data) / len(forecast_data)
        if avg_humidity > 70:
            patterns.append("رطوبت بالا در روزهای آینده")
            
        # الگوهای فصلی
        current_month = datetime.now().month
        if 3 <= current_month <= 5:  # بهار
            patterns.append("الگوی آب‌وهوایی بهاری با تغییرات ناگهانی")
        elif 6 <= current_month <= 8:  # تابستان
            patterns.append("الگوی آب‌وهوایی پایدار تابستانی")
        elif 9 <= current_month <= 11:  # پاییز
            patterns.append("الگوی بارشی پاییزی")
        else:  # زمستان
            patterns.append("الگوی سرد زمستانی")
            
        # احتمال بارش در 48 ساعت آینده
        rain_probability = 0
        if current_data['humidity'] > 70:
            rain_probability += 30
        if any('ابری' in day['description'] for day in forecast_data[:2]):
            rain_probability += 40
        if any(day['temp'] < 5 for day in forecast_data[:2]):
            rain_probability += 20
        rain_probability = min(100, rain_probability)
        
        # اعتماد به پیش‌بینی
        prediction_confidence = 75  # مقدار پایه
        if self.is_trained:
            prediction_confidence += 15
        
        return {
            'patterns': patterns,
            'rain_probability': rain_probability,
            'prediction_confidence': prediction_confidence
        }