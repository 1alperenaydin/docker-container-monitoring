import time, requests, psycopg2
from datetime import datetime

db = psycopg2.connect(host="postgres-container", port=5432, database="metricsdb", user="postgres", password="postgres123")
url = "http://cadvisor:8080/api/v1.3/subcontainers/"

print("Metrik toplayıcı başlatıldı...", flush=True)

while True:
    try:
        data = requests.get(url).json()
        app = [c for c in data if "app-container" in str(c)][0]
        stat = app["stats"][-1]

        cpu = stat["cpu"]["usage"]["total"]
        mem = stat["memory"]["usage"]

        cur = db.cursor()
        cur.execute(
            "INSERT INTO metrics (timestamp, container_name, cpu_usage, memory_usage) VALUES (%s,%s,%s,%s)",
            (datetime.now(), "app-container", cpu, mem)
        )
        db.commit()
        cur.close()

        print("Kaydedildi | CPU:", cpu, "| Memory:", mem, flush=True)
        time.sleep(5)

    except Exception as e:
        print("Hata:", e, flush=True)
        time.sleep(5)
