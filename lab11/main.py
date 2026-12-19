import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

#Задание 1

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

# fig, ax = plt.subplots()
# ax.plot(days,visitors, marker='o')
# ax.set_title('Посещения библиотеки за неделю')
# ax.set_xlabel('День недели')
# ax.set_ylabel("Посетители, чел")
# 

# plt.savefig(charts/'01_library.png', dpi=150)
# plt.show()

# Задание 2

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

# fig, ax = plt.subplots()
# bars=ax.bar(courses, students)

# ax.bar_label(bars)
# ax.set_title('Запись на факультативы')
# ax.set_xlabel('Факультатив')
# ax.set_ylabel('Студенты, чел.')
# ax.set_ylim(0,40)

# plt.savefig(charts/'02_courses.png', dpi=150)
# plt.show()

#Задание 3

# travel_minutes = np.array([
#     8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
#     18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
#     28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
# ])

# fig, ax = plt.subplots()
# ax.hist(travel_minutes, bins=6)
# ax.set_title('Время на дорогу до университета')
# ax.set_xlabel('Время, мин')
# ax.set_ylabel('Число студентов')
# ax.grid(axis = "y")

# plt.savefig(charts/'03_travel_time.png', dpi=150)
# plt.show()

#Задание 4

# study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
# test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

# fig, ax = plt.subplots()
# skat = ax.scatter(study_hours, test_score, s=70,  alpha=0.7)
# ax.set_title('Подготовка и результат теста')
# ax.set_xlabel('Подготовка, часы')

# plt.savefig(charts/'04_travel_time.png', dpi=150)
# plt.show()

#Задание 5

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot()
axes[1].plot()
axes[0].plot(days,visitors, marker='o')
axes[0].set_title('Посещения библиотеки за неделю')
axes[0].set_xlabel('День недели')
ax.set_ylabel("Посетители, чел")



