import pandas as pd
from datetime import datetime

def save_report(data, alerts):

    report = {
        "City": [data["city"]],
        "Temperature": [data["temperature"]],
        "Humidity": [data["humidity"]],
        "Condition": [data["condition"]],
        "Alerts": [", ".join(alerts)],
        "Timestamp": [datetime.now()]
    }

    df = pd.DataFrame(report)

    df.to_csv("reports/weather_report.csv", index=False)

    print("Report saved successfully")