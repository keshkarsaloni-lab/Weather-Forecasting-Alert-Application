def analyze_weather(temperature, humidity, condition):

    insights = []

    # Temperature analysis
    if temperature >= 40:
        insights.append("🔥 Extremely hot weather conditions.")

    elif temperature >= 30:
        insights.append("☀ Warm weather conditions.")

    elif temperature >= 20:
        insights.append("🌤 Pleasant weather conditions.")

    else:
        insights.append("❄ Cold weather conditions.")

    # Humidity analysis
    if humidity > 85:
        insights.append("💧 Very high humidity detected.")

    elif humidity > 60:
        insights.append("🌫 Moderate humidity levels.")

    else:
        insights.append("✅ Comfortable humidity levels.")

    # Weather condition analysis
    if condition.lower() == "rain":
        insights.append("☔ Carry an umbrella.")

    elif condition.lower() == "thunderstorm":
        insights.append("⛈ Avoid outdoor activities.")

    elif condition.lower() == "clouds":
        insights.append("☁ Cloudy weather expected.")

    elif condition.lower() == "clear":
        insights.append("🌞 Clear sky conditions.")

    return insights