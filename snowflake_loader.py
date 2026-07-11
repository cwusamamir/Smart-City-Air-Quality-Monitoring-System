import os
import csv
import snowflake.connector
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

try:
    conn = snowflake.connector.connect(
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )

    print("✅ Connected to Snowflake")

    cur = conn.cursor()

    with open("data/iot_readings.csv", "r") as file:
        reader = csv.DictReader(file)

        count = 0

        for row in reader:
            cur.execute("""
                INSERT INTO IOT_READINGS
                (
                    sensor_id,
                    city,
                    zone_type,
                    pm25,
                    pm10,
                    co2_ppm,
                    temperature_c,
                    humidity_pct,
                    wind_speed_kmh,
                    aqi_value,
                    severity,
                    recorded_at
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                row["sensor_id"],
                row["city"],
                row["zone_type"],
                float(row["pm25"]),
                float(row["pm10"]),
                float(row["co2_ppm"]),
                float(row["temperature_c"]),
                float(row["humidity_pct"]),
                float(row["wind_speed_kmh"]),
                float(row["aqi_value"]),
                row["severity"],
                row["recorded_at"]
            ))

            count += 1

    conn.commit()

    print(f"✅ {count} rows uploaded successfully!")

except Exception as e:
    print("❌ ERROR:")
    print(e)

finally:
    try:
        cur.close()
        conn.close()
    except:
        pass