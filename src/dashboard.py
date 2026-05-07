import streamlit as st

from weather_api import get_weather
from alert_system import generate_alerts
from forecast_analysis import analyze_weather

# Dashboard title
st.title("🌦 Weather Forecast & Alert Application")

# User input
city = st.text_input("Enter City Name")

# Search button
if st.button("Get Weather"):

    data = get_weather(city)

    # Error handling
    if data.get("cod") != 200:
        st.error(data.get("message"))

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

        # Generate insights
        insights = analyze_weather(
            temperature,
            humidity,
            condition
        )

        # Weather report
        st.subheader("📊 Weather Report")

        st.write(f"**City:** {city_name}")
        st.write(f"**Temperature:** {temperature}°C")
        st.write(f"**Humidity:** {humidity}%")
        st.write(f"**Condition:** {condition}")
        st.write(f"**Description:** {description}")
        st.write(f"**Wind Speed:** {wind_speed} m/s")

        # Alerts
        st.subheader("⚠ Weather Alerts")

        if alerts:
            for alert in alerts:
                st.warning(alert)

        else:
            st.success("No weather alerts")

        # Insights
        st.subheader("🧠 Weather Insights")

        for insight in insights:
            st.info(insight)