import random
import time
import csv
from datetime import datetime

CSV_FILE = "data/iot_readings.csv"

SENSORS = [
    {"sensor_id": "PKS_KHI_IND_01", "city": "Karachi", "zone": "Industrial"},
    {"sensor_id": "PKS_KHI_TRF_02", "city": "Karachi", "zone": "Traffic"},
    {"sensor_id": "PKS_LHR_RES_01", "city": "Lahore", "zone": "Residential"},
    {"sensor_id": "PKS_LHR_IND_02", "city": "Lahore", "zone": "Industrial"},
    {"sensor_id": "PKS_ISB_PRK_01", "city": "Islamabad", "zone": "Park"},
    {"sensor_id": "PKS_ISB_TRF_02", "city": "Islamabad", "zone": "Traffic"},
    {"sensor_id": "PKS_PEW_IND_01", "city": "Peshawar", "zone": "Industrial"},
    {"sensor_id": "PKS_PEW_RES_02", "city": "Peshawar", "zone": "Residential"},
    {"sensor_id": "PKS_MUL_TRF_01", "city": "Multan", "zone": "Traffic"},
    {"sensor_id": "PKS_MUL_PRK_02", "city": "Multan", "zone": "Park"}
]
ZONE_BASE = {
    "Industrial": {"pm25": (80, 120), "co2": (600, 900), "temp": (30, 42)},
    "Traffic": {"pm25": (55, 80), "co2": (500, 700), "temp": (28, 40)},
    "Residential": {"pm25": (25, 50), "co2": (420, 500), "temp": (25, 38)},
    "Park": {"pm25": (8, 20), "co2": (400, 430), "temp": (22, 35)}
}


def get_severity(pm25):
    if pm25 <= 12:
        return 50, "GOOD"
    elif pm25 <= 35.4:
        return 100, "MODERATE"
    elif pm25 <= 55.4:
        return 150, "UNHEALTHY FOR SENSITIVE"
    elif pm25 <= 150.4:
        return 200, "UNHEALTHY"
    elif pm25 <= 250.4:
        return 300, "VERY UNHEALTHY"
    else:
        return 500, "HAZARDOUS"


def generate_reading(sensor):
    base = ZONE_BASE[sensor["zone"]]

    pm25 = round(random.uniform(*base["pm25"]), 2)

    # 15% anomaly chance
    if random.random() < 0.15:
        pm25 *= random.uniform(2.5, 4)

    pm25 = round(min(pm25, 500), 2)

    pm10 = round(pm25 + random.uniform(10, 80), 2)
    co2 = round(random.uniform(*base["co2"]), 2)
    temp = round(random.uniform(*base["temp"]), 2)
    humidity = round(random.uniform(10, 90), 2)
    wind = round(random.uniform(0, 60), 2)

    aqi, severity = get_severity(pm25)

    return [
        sensor["sensor_id"],
        sensor["city"],
        sensor["zone"],
        pm25,
        pm10,
        co2,
        temp,
        humidity,
        wind,
        aqi,
        severity,
        datetime.utcnow().isoformat()
    ]
def save_to_csv():
    header = [
        "sensor_id",
        "city",
        "zone_type",
        "pm25",
        "pm10",
        "co2_ppm",
        "temperature_c",
        "humidity_pct",
        "wind_speed_kmh",
        "aqi_value",
        "severity",
        "recorded_at",
    ]

    # Header sirf pehli dafa likho
    try:
        with open(CSV_FILE, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
    except FileExistsError:
        pass

    while True:
        rows = []

        for sensor in SENSORS:
            reading = generate_reading(sensor)
            rows.append(reading)

            if reading[10] in ["UNHEALTHY", "VERY UNHEALTHY", "HAZARDOUS"]:
                print(f"⚠ ALERT: {reading[1]} | {reading[0]} | AQI={reading[9]} | {reading[10]}")

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print(f"✅ {len(rows)} readings saved at {datetime.utcnow().strftime('%H:%M:%S')}")
        time.sleep(10)


if __name__ == "__main__":
    save_to_csv()