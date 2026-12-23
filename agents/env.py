from common import get_json, save
POS = "latitude=44.77&longitude=17.19&timezone=Europe%2FSarajevo"  # Banja Luka
w = get_json(f"https://api.open-meteo.com/v1/forecast?{POS}&current=temperature_2m"
             "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&forecast_days=4")
a = get_json(f"https://air-quality-api.open-meteo.com/v1/air-quality?{POS}&current=european_aqi,pm2_5,pm10")
now, d, air = w["current"], w["daily"], a["current"]
items = [{"title": f"Now {now['temperature_2m']} °C"},
         {"title": f"Air quality index {air['european_aqi']} (European AQI, lower is better)",
          "note": f"PM2.5 {air['pm2_5']} µg/m³, PM10 {air['pm10']} µg/m³"}]
for day, hi, lo, rain in zip(d["time"], d["temperature_2m_max"], d["temperature_2m_min"],
                             d["precipitation_probability_max"]):
    items.append({"title": f"{day}: {lo} to {hi} °C", "note": f"Chance of precipitation {rain}%"})
save("env", items)
