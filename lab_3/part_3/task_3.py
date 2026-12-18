import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad


hours = np.array([0, 2, 5, 8, 11, 14, 17, 20, 22, 24])
temps = np.array([15.2, 14.5, 13.8, 16.5, 20.1, 24.3, 23.8, 20.5, 18.0, 16.0])

day = np.arange(0, 25, 1)
f = interp1d(hours, temps, kind='cubic')
hours_temp = f(day)

res_min = minimize_scalar(f, bounds=(0, 24), method="bounded")
res_max = minimize_scalar(lambda t: -f(t), bounds=(0, 24), method="bounded")

area = quad(lambda t: float(f(t)),0,24)[0]
temp_avg = area / 24


temp_22_1 = root_scalar(lambda t: f(t) - 22, bracket=[11, 14], method="brentq").root
temp_22_2 = root_scalar(lambda t: f(t) - 22, bracket=[17, 20], method="brentq").root

t_dense = np.linspace(0, 24, 300)

plt.figure(figsize=(10, 5))
plt.plot(t_dense, f(t_dense), label="Температура", color="royalblue", linewidth=2)
plt.scatter(hours, temps, color="black", zorder=5, label="Исходные замеры")
plt.scatter([res_max.x, res_min.x], [-res_max.fun, res_min.fun], color="red", s=80, zorder=6, label="Максимум / Минимум")
plt.axhline(22, color="green", linestyle="--", label="Порог 22°C")
plt.scatter([temp_22_1, temp_22_2], [22, 22], color="green", s=70, zorder=6, label="Пересечение 22°C")

plt.title("Суточная динамика температуры датчика")
plt.xlabel("Время суток, ч")
plt.ylabel("Температура, °C")
plt.xticks(np.arange(0, 25, 2))
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()