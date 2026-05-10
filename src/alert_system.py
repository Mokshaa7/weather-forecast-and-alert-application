def generate_alerts(data):

    alerts = []

    if data["temperature"] > 35:
        alerts.append("High Temperature Alert")

    if data["humidity"] > 80:
        alerts.append("High Humidity Alert")

    if data["condition"].lower() == "rain":
        alerts.append("Rain Alert")

    if len(alerts) == 0:
        alerts.append("No severe alerts")

    return alerts