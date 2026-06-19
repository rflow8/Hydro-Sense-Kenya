import matplotlib.pyplot as plt
import pandas as pd


def plot_moisture_trends(soil_df):
    plt.figure(figsize=(10, 5))
    for zone in soil_df["zone_id"].unique():
        subset = soil_df[soil_df["zone_id"] == zone]
        plt.plot(subset["timestamp"], subset["soil_moisture_pct"], label=zone)
    plt.title("Soil Moisture Trends Across Farm Zones")
    plt.ylabel("Moisture %")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    return plt


def plot_rainfall_tank(weather_daily, soil_df):
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.bar(
        weather_daily["date"],
        weather_daily["rainfall_mm"],
        color="blue",
        alpha=0.3,
        label="Rainfall",
    )
    ax1.set_ylabel("Rainfall (mm)")
    ax2 = ax1.twinx()
    daily_tank = soil_df.groupby(soil_df["timestamp"].dt.date)[
        "tank_level_liters"
    ].mean()
    ax2.plot(
        pd.to_datetime(daily_tank.index),
        daily_tank.values,
        color="red",
        label="Avg Tank Level",
    )
    ax2.set_ylabel("Liters")
    plt.title("Rainfall Impact on Reservoir Tank Levels")
    plt.tight_layout()
    return plt


def plot_pump_efficiency(soil_df):
    plt.figure(figsize=(8, 6))
    plt.scatter(
        soil_df["pump_flow_lpm"], soil_df["pump_power_watts"], alpha=0.5, color="green"
    )
    plt.title("Pump Efficiency: Flow Rate vs Power Consumption")
    plt.xlabel("Flow Rate (LPM)")
    plt.ylabel("Power (Watts)")
    plt.tight_layout()
    return plt


def plot_optimization_results(days, optimized_s, min_s, irrigation_log, zone_name):
    plt.figure(figsize=(10, 5))
    plt.plot(optimized_s, label="Optimized Soil Moisture", color="green")
    plt.axhline(min_s, color="red", linestyle="--", label="Stress Threshold")
    plt.bar(
        range(days), irrigation_log, alpha=0.5, label="Irrigation (mm)", color="cyan"
    )
    plt.title(f"Optimized Irrigation Schedule - {zone_name}")
    plt.xlabel("Days")
    plt.ylabel("Moisture % / Irrigation mm")
    plt.legend()
    plt.tight_layout()
    return plt
