import matplotlib.pyplot as plt

def plot_temperature(temp):

    plt.figure(figsize=(5,5))

    plt.bar(["Temperature"], [temp])

    plt.title("Current Temperature")

    plt.ylabel("Temperature (°C)")

    plt.savefig("outputs/charts/temperature_chart.png")

    plt.show()