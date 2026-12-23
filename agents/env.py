from common import get_json, save
POS = "latitude=44.77&longitude=17.19&timezone=Europe%2FSarajevo"  # Banja Luka
w = get_json(f"https://api.open-meteo.com/v1/forecast?{POS}&current=temperature_2m,weather_code"
             "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max&forecast_days=4")
a = get_json(f"https://air-quality-api.open-meteo.com/v1/air-quality?{POS}&current=european_aqi,pm2_5,pm10")
now, d, air = w["current"], w["daily"], a["current"]
items = [{"title": f"Now {now['temperature_2m']} °C", "temp": now["temperature_2m"], "code": now["weather_code"]},
         {"title": f"Air quality index {air['european_aqi']}", "aqi": air["european_aqi"],
          "note": f"PM2.5 {air['pm2_5']} µg/m³, PM10 {air['pm10']} µg/m³"}]
for day, code, hi, lo, rain in zip(d["time"], d["weather_code"], d["temperature_2m_max"],
                                   d["temperature_2m_min"], d["precipitation_probability_max"]):
    items.append({"title": f"{day}: {lo} to {hi} °C", "note": f"Chance of precipitation {rain}%",
                  "day": day, "code": code, "hi": hi, "lo": lo, "rain": rain})
save("env", items)
