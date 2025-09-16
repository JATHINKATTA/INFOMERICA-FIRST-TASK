import os
import psycopg2
from docx import Document

# === Database Connection ===
conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="#Jathin08",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# === Folder to save files ===
output_folder = "emp_offer_letters"

# Create folder if it doesn’t exist
os.makedirs(output_folder, exist_ok=True)

# === Fetch employee id + details ===
cur.execute("SELECT emp_id, details FROM employee;")
rows = cur.fetchall()

for row in rows:
    emp_id = row[0]   # primary key
    emp = row[1]      # JSON dict
    emp_name = emp["emp_name"]
    salary = emp["salary"]
    joining_date = emp["joining_date"]
    email_id=emp["email"]
    department=emp["department"]
    department_id=emp["department_id"]
    job_role=emp["job_title"]

    # === Create Word document ===
    doc = Document()
    message = (
        f"Hi {emp_name},\n\n"
        f"Congrats! You got selected in infomerica.\n"
        f"In the department of {department}.\n"
        f"Your department id will be {department_id}.\n"
        f"Your job role will be {job_role}.\n"
        f"Your joining date will be {joining_date}.\n"
        f"Your salary will be {salary}.\n"
        f"This is your email id {email_id}.\n"
    )
    doc.add_paragraph(message)

    # === Save file in the folder as emp_id.docx ===
    file_path = os.path.join(output_folder, f"{emp_id}.docx")
    doc.save(file_path)

cur.close()
conn.close()

print(f"All offer letters saved in folder: {output_folder}")
