import psycopg2
import json
DB_CONFIG = {
    "host": "localhost",
    "database": "postgres",
    "user": "postgres",
    "password": "#Jathin08",
    "port": 5432
}
def get_connection():
    return psycopg2.connect(**DB_CONFIG)
def insert_employee():
    print("\nEnter Employee Details:")
    emp_name = input("Name: ")
    job_title = input("Job Title: ")
    department = input("Department: ")
    email = input("Email: ")
    phone = input("Phone: ")
    salary = int(input("Salary: "))

    employee_data = {
        "emp_name": emp_name,
        "job_title": job_title,
        "department": department,
        "email": email,
        "phone": phone,
        "salary": salary
    }

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO employee (details) VALUES (%s)",
        [json.dumps(employee_data)]
    )
    conn.commit()
    cur.close()
    conn.close()
    print(f"Employee '{emp_name}' inserted successfully!")
def fetch_employees():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT emp_id, details FROM employee;")
    rows = cur.fetchall()
    if not rows:
        print("\nNo employees found.")
    else:
        print("\nAll Employees in Database:\n")
        for emp_id, details in rows:
            print(f"Employee ID: {emp_id}")
            print(f"Name: {details['emp_name']}")
            print(f"Job: {details['job_title']}")
            print(f"Department: {details['department']}")
            print(f"Email: {details['email']}")
            print(f"Phone: {details['phone']}")
            print(f"Salary: {details['salary']}")
            print("-" * 40)

    cur.close()
    conn.close()
if __name__ == "__main__":
    while True:
        print("1. Insert New Employee")
        print("2. Fetch All Employees")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            insert_employee()
        elif choice == "2":
            fetch_employees()
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")