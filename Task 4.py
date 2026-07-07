employees = [
    {"name": "Олена", "department": "Marketing", "salary": 25000},
    {"name": "Ігор", "department": "IT", "salary": 55000},
    {"name": "Наталія", "department": "Marketing", "salary": 28000},
    {"name": "Олег", "department": "HR", "salary": 22000},
    {"name": "Андрій", "department": "IT", "salary": 48000},
    {"name": "Марія", "department": "IT", "salary": 52000}
]

def get_department_stats(employee_list, target_dept):
    dept_employees = [employee for employee in employee_list if employee["department"] == target_dept]
    average_salary = sum(employee["salary"] for employee in dept_employees) / len(dept_employees)
    best_employee = max(dept_employees, key = lambda x: x["salary"])
    return {
        "department": target_dept,
        "average_salary": round(average_salary, 2),
        "top_earner": best_employee["name"],
        "count": len(dept_employees)
    }

print(get_department_stats(employees, "IT"))
print(get_department_stats(employees, "Marketing"))
print(f'Загальні витрати компанії на співробітників: {sum(employee["salary"] for employee in employees)}.')
