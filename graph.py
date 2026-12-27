import psycopg2
import matplotlib.pyplot as plt

conn = psycopg2.connect(
    host="localhost",
    database="metricsdb",
    user="postgres",
    password="postgres123",
    port=5432
)

cur = conn.cursor()

cur.execute("""
    SELECT timestamp, cpu_usage, memory_usage
    FROM metrics
    ORDER BY timestamp
""")

rows = cur.fetchall()

timestamps = [row[0] for row in rows]
raw_cpu = [row[1] for row in rows]
memory_values = [row[2] / (1024 * 1024) for row in rows]

cpu_values = [0]
for i in range(1, len(raw_cpu)):
    cpu_values.append(raw_cpu[i] - raw_cpu[i - 1])

plt.figure()
plt.plot(timestamps, cpu_values)
plt.xlabel("Zaman")
plt.ylabel("CPU Kullanımı Değişimi")
plt.title("CPU Kullanımının Zamana Göre Değişimi")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("cpu_usage.png")

plt.figure()
plt.plot(timestamps, memory_values)
plt.xlabel("Zaman")
plt.ylabel("Bellek Kullanımı (MB)")
plt.title("Bellek Kullanımının Zamana Göre Değişimi")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("memory_usage.png")

cur.close()
conn.close()

print("Grafikler güncellendi.")
