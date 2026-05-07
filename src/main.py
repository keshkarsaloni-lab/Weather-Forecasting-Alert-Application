from weather_api import get_weather
from alert_system import generate_alerts
from visualization import create_weather_chart
from report_generator import save_weather_report
from forecast_analysis import analyze_weather

city = input("Enter city name: ")

data = get_weather(city)

# Error handling
if data.get("cod") != 200:
    print("\nError:", data.get("message"))

else:
    # Extract weather details
    city_name = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["main"]
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    # Generate alerts
    alerts = generate_alerts(
        temperature,
        humidity,
        condition,
        wind_speed
    )

    # Generate weather insights
    insights = analyze_weather(
        temperature,
        humidity,
        condition
    )

    # Display weather report
    print("\n====== WEATHER REPORT ======")
    print(f"City: {city_name}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")
    print(f"Description: {description}")
    print(f"Wind Speed: {wind_speed} m/s")

    # Display alerts
    print("\n====== WEATHER ALERTS ======")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("✅ No weather alerts")

    # Display insights
    print("\n====== WEATHER INSIGHTS ======")

    for insight in insights:
        print(insight)

    # Create weather chart
    create_weather_chart(
        city_name,
        temperature,
        humidity
    )

    # Save weather report
    save_weather_report(
        city_name,
        temperature,
        humidity,
        condition,
        description,
        wind_speed
    )