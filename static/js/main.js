document.addEventListener('DOMContentLoaded', function() {
    const cityInput = document.getElementById('city-input');
    const searchButton = document.getElementById('search-button');
    const weatherData = document.getElementById('weather-data');
    const forecast = document.getElementById('forecast');
    const aiInsights = document.getElementById('ai-insights');
    const apiKey = 'YOUR_OPENWEATHERMAP_API_KEY'; // باید با کلید API خود جایگزین کنید

    // رویداد کلیک دکمه جستجو
    searchButton.addEventListener('click', function() {
        const city = cityInput.value.trim();
        if (city) {
            getWeatherData(city);
        }
    });

    // رویداد فشردن کلید Enter
    cityInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const city = cityInput.value.trim();
            if (city) {
                getWeatherData(city);
            }
        }
    });

    // دریافت داده‌های آب‌وهوا
    function getWeatherData(city) {
        // نمایش لودینگ
        showLoading();

        // دریافت داده‌های فعلی آب‌وهوا
        fetch(`/api/weather?city=${encodeURIComponent(city)}`)
            .then(response => {
                if (!response.ok) {
                    throw new Error('شهر مورد نظر یافت نشد.');
                }
                return response.json();
            })
            .then(data => {
                displayCurrentWeather(data.current);
                displayForecast(data.forecast);
                displayAIInsights(data.ai_insights);
                
                // نمایش بخش‌های مخفی
                weatherData.classList.remove('d-none');
                forecast.classList.remove('d-none');
                aiInsights.classList.remove('d-none');
                
                // رسم نمودارها
                createComparisonChart(data.comparison);
            })
            .catch(error => {
                console.error('Error:', error);
                alert(error.message);
            })
            .finally(() => {
                hideLoading();
            });
    }

    // نمایش آب‌وهوای فعلی
    function displayCurrentWeather(data) {
        document.getElementById('city-name').textContent = data.city_name;
        document.getElementById('current-date').textContent = new Date().toLocaleDateString('fa-IR');
        document.getElementById('current-temp').textContent = `${data.temp}°C`;
        document.getElementById('weather-desc').textContent = data.description;
        document.getElementById('humidity').textContent = data.humidity;
        document.getElementById('wind-speed').textContent = data.wind_speed;
        document.getElementById('weather-icon').src = `http://openweathermap.org/img/wn/${data.icon}@2x.png`;
    }

    // نمایش پیش‌بینی 5 روزه
    function displayForecast(forecastData) {
        const forecastRow = document.getElementById('forecast-row');
        forecastRow.innerHTML = '';
        
        forecastData.forEach(day => {
            const col = document.createElement('div');
            col.className = 'col';
            
            col.innerHTML = `
                <div class="forecast-card">
                    <div class="forecast-date">${day.date}</div>
                    <img src="http://openweathermap.org/img/wn/${day.icon}.png" class="forecast-icon">
                    <div class="forecast-temp">${day.temp_max}° / ${day.temp_min}°</div>
                    <div>${day.description}</div>
                </div>
            `;
            
            forecastRow.appendChild(col);
        });
    }

    // نمایش تحلیل‌های هوش مصنوعی
    function displayAIInsights(insights) {
        const patternsList = document.getElementById('ai-patterns');
        patternsList.innerHTML = '';
        
        insights.patterns.forEach(pattern => {
            const li = document.createElement('li');
            li.textContent = pattern;
            patternsList.appendChild(li);
        });
        
        const rainProbability = document.getElementById('rain-probability');
        rainProbability.style.width = `${insights.rain_probability}%`;
        rainProbability.textContent = `${insights.rain_probability}%`;
        
        const predictionConfidence = document.getElementById('prediction-confidence');
        predictionConfidence.style.width = `${insights.prediction_confidence}%`;
        predictionConfidence.textContent = `${insights.prediction_confidence}%`;
    }

    // نمایش وضعیت لودینگ
    function showLoading() {
        searchButton.disabled = true;
        searchButton.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> در حال دریافت...';
    }

    // مخفی کردن وضعیت لودینگ
    function hideLoading() {
        searchButton.disabled = false;
        searchButton.textContent = 'جستجو';
    }
});