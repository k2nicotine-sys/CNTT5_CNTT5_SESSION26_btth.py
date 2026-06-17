from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        emp_type = "Unknown"
        if isinstance(self, FullTimeEmployee):
            emp_type = "Full-time"
        elif isinstance(self, PartTimeEmployee):
            emp_type = "Part-time"
        elif isinstance(self, InternEmployee):
            emp_type = "Intern"

        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | Loại: {emp_type}")

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        salary = self.base_salary + self.bonus
        print(f"{self.employee_id} | {self.name} | Lương: {salary:,.0f} VND")


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        salary = self.working_hours * self.hourly_rate
        print(f"{self.employee_id} | {self.name} | Lương: {salary:,.0f} VND")


class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self):
        salary = self.allowance
        print(f"{self.employee_id} | {self.name} | Lương: {salary:,.0f} VND")


employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]


def get_num_inp(label):
    while True:
        value = input(label).strip()

        if value not in ("1", "2", "3"):
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            continue

        return value


def display_employees(employees):
    print("--- DANH SÁCH NHÂN VIÊN ---")
    for employee in employees:
        employee.display_info()


def display_salaries(employees):
    print("--- BẢNG LƯƠNG NHÂN VIÊN ---")
    for employee in employees:
        employee.calculate_salary()


while True:
    print("""=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================""")

    choice = get_num_inp("Chọn chức năng (1-3): ")
    print()

    match choice:
        case "1":
            display_employees(employees)
            print()

        case "2":
            display_salaries(employees)
            print()

        case "3":
            print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
            break