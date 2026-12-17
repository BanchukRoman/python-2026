import numpy as np

np.random.seed(67)

students = np.array([
    "Иванов", "Петров", "Сидоров", "Смирнов", "Кузнецов",
    "Попов", "Васильев", "Соколов", "Михайлов", "Новиков",
    "Фёдоров", "Морозов", "Волков", "Алексеев", "Лебедев",
    "Семёнов", "Егоров", "Павлов", "Козлов", "Степанов",
    "Николаев", "Орлов"
])

subjects = np.array(["Матанализ", "АГиЛА", "Оптика", "Пайтон", "Базы данных"])

grades = np.random.randint(4, 11, size=(len(students), len(subjects)))



students_avg = np.mean(grades, axis=1)
max_student = np.argmax(students_avg)
min_student = np.argmin(students_avg)

conditions = [
    students_avg < 5,
    students_avg < 7,
    students_avg < 8,
    students_avg < 9
]
choices = [0, 250, 300, 350]

grants = np.select(conditions, choices, default=400)


subjects_avg = np.mean(grades, axis=0)
max_subjects = np.argmax(subjects_avg)
min_subjects = np.argmin(subjects_avg)


header = f"{'Студент':<12} | " + " | ".join(f"{subj:<15}" for subj in subjects) + f"{' | Средний':<15}" + " | Стипендия"
print(header)
print("-" * len(header))
for i in range(len(students)):
    row_grades = " | ".join(f"{g:<15}" for g in grades[i])
    print(f"{students[i]:<12} | {row_grades} |  {students_avg[i]:<11.2f} | {grants[i]}")

print(f"Самый умный: {students[max_student]} - {students_avg[max_student]:.2f}")
print(f"Самый глупый: {students[min_student]} - {students_avg[min_student]:.2f}")
print(f"Самый легкий предмет: {subjects[max_subjects]} - {subjects_avg[max_subjects]:.2f}")
print(f"Самый сложный предмет: {subjects[min_subjects]} - {subjects_avg[min_subjects]:.2f}")
