running = True

while running:
    employe_id = input("Nhập id nhân viên ")
    emp_fullname = input("Nhập họ tên nhân viên ")
    salary = float(input("Nhập lương nhân viên "))
    kpi_performance = float(input("Nhập điểm KPI(1.0 up to 5.0 "))
    year_experience = int(input("Nhập năm kinh nghiệm "))


    while not bool(employe_id.strip()):
        employe_id = input("Nhập lại id nhân viên ")

    while salary < 0:
        salary = float(input("slary out of range,Nhập lại lương nhân viên: "))

    while kpi_performance < 1 or kpi_performance > 5:
        kpi_performance = float(input("out of range,Nhập lại điểm KPI(1.0 up to 5.0) "))

    while year_experience < 0:
        year_experience = int(input("out of range,Nhập lại năm kinh nghiệm "))

    print("\nE profile")
    print(f"- ID: {employe_id}")
    print(f"- Name: {emp_fullname}")
    print(f"- Salary: {salary}")
    print(f"- KPI score: {kpi_performance} / 5.0")
    print(f"- Experiences: {year_experience} years")

    print("\nIT SYSTEM LOG")
    print(f"- ID:          |{type(employe_id)}")
    print(f"- Name:        |{type(emp_fullname)}")
    print(f"- Salary:      |{type(salary)}")
    print(f"- KPI score:   |{type(kpi_performance)} / 5.0")
    print(f"- Experiences: |{type(year_experience)} years")

    running = True if input("Có muốn tiếp tục không(y/n): ") == "y" else False