from config import TEMP_THRESHOLD, HUMIDITY_THRESHOLD

def generate_alerts(temperature, humidity, condition, wind_speed):

    alerts = []

    # High temperature alert
    if temperature > TEMP_THRESHOLD:
        alerts.append("⚠ High Temperature Alert")

    # High humidity alert
    if humidity > HUMIDITY_THRESHOLD:
        alerts.append("⚠ High Humidity Alert")

    # Rain alert
    if condition.lower() == "rain":
        alerts.append("🌧 Rain Expected")

    # Storm alert
    if condition.lower() == "thunderstorm":
        alerts.append("⛈ Storm Warning")

    # Strong wind alert
    if wind_speed > 15:
        alerts.append("💨 Strong Wind Alert")

    return alerts