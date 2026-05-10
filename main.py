from src.api_handler import fetch_weather_data
from src.weather_parser import parse_weather_data
from src.alert_system import generate_alerts
from src.report_generator import save_report
from src.visualization import plot_temperature

city = input("Enter city name: ")

weather_data = fetch_weather_data(city)

if weather_data:
    parsed_data = parse_weather_data(weather_data)

    print("\nCurrent Weather")
    print(parsed_data)

    alerts = generate_alerts(parsed_data)

    print("\nAlerts")
    for alert in alerts:
        print(alert)

    save_report(parsed_data, alerts)

    plot_temperature(parsed_data["temperature"])