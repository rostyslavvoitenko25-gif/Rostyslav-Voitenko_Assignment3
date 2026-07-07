exam_results = [
    {"student_name": "Анна", "score": 91},
    {"student_name": "Богдан", "score": 58},
    {"student_name": "Вікторія", "score": 75},
    {"student_name": "Григорій", "score": 45}
]

passing_score = 60  # Прохідний бал
success = []
for student in exam_results:
    if student["score"] >= passing_score:
        student["passed"] = True
        success.append(student)
    else:
        student["passed"] = False

print(exam_results)
print(f"Успішно склали тест {len(success)} з {len(exam_results)} студентів, відсоток успішності: {len(success) / len(exam_results)*100}%.")
average_score = sum(student["score"] for student in exam_results) / len(exam_results)
print(f"Середній бал: {average_score}.")