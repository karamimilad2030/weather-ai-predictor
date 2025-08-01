// تابع ایجاد نمودار مقایسه‌ای بین پیش‌بینی استاندارد و هوش مصنوعی
function createComparisonChart(data) {
    const ctx = document.getElementById('comparison-chart').getContext('2d');
    
    // اگر نمودار قبلاً ایجاد شده، آن را از بین ببرید
    if (window.comparisonChart instanceof Chart) {
        window.comparisonChart.destroy();
    }
    
    window.comparisonChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: [
                {
                    label: 'پیش‌بینی استاندارد',
                    data: data.standard_predictions,
                    borderColor: 'rgba(255, 99, 132, 1)',
                    backgroundColor: 'rgba(255, 99, 132, 0.2)',
                    borderWidth: 2,
                    tension: 0.3
                },
                {
                    label: 'پیش‌بینی هوش مصنوعی',
                    data: data.ai_predictions,
                    borderColor: 'rgba(54, 162, 235, 1)',
                    backgroundColor: 'rgba(54, 162, 235, 0.2)',
                    borderWidth: 2,
                    tension: 0.3
                },
                {
                    label: 'دمای واقعی',
                    data: data.actual_temps,
                    borderColor: 'rgba(75, 192, 192, 1)',
                    backgroundColor: 'rgba(75, 192, 192, 0.2)',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    tension: 0.3
                }
            ]
        },
        options: {
            responsive: true,
            plugins: {
                title: {
                    display: true,
                    text: 'مقایسه دقت پیش‌بینی دما (°C)',
                    font: {
                        size: 16
                    }
                },
                tooltip: {
                    mode: 'index',
                    intersect: false
                },
                legend: {
                    position: 'bottom',
                    labels: {
                        font: {
                            family: 'Vazirmatn'
                        }
                    }
                }
            },
            scales: {
                y: {
                    title: {
                        display: true,
                        text: 'دما (°C)',
                        font: {
                            family: 'Vazirmatn'
                        }
                    },
                    ticks: {
                        font: {
                            family: 'Vazirmatn'
                        }
                    }
                },
                x: {
                    ticks: {
                        font: {
                            family: 'Vazirmatn'
                        }
                    }
                }
            }
        }
    });
}