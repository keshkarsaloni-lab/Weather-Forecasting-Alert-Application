import matplotlib.pyplot as plt

def create_weather_chart(city, temperature, humidity):

    labels = ["Temperature (°C)", "Humidity (%)"]
    values = [temperature, humidity]

    # Create bar chart
    plt.figure(figsize=(6, 5))

    plt.bar(labels, values)

    # Chart title
    plt.title(f"Weather Report for {city}")

    # Y-axis label
    plt.ylabel("Values")

    # Save chart
    plt.savefig(f"charts/{city}_weather_chart.png")

    # Show chart
    plt.show()