from mysql.connector import connect

# connect to MySQL
db = connect(
    host="localhost",
    user="root",
    password=""
)

cursor = db.cursor()

# create database
cursor.execute("CREATE DATABASE IF NOT EXISTS hospital")
cursor.execute("USE hospital")

# create staff table
cursor.execute("""
CREATE TABLE IF NOT EXISTS staff(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    cnic VARCHAR(20),
    age INT,
    phone VARCHAR(20)
)
""")

# insert into staff
insert_staff = """
INSERT INTO staff(name, cnic, age, phone)
VALUES (%s, %s, %s, %s)
"""
staff_values = ("Azeem", "33291-2345678-9", 40, "03001454525")
cursor.execute(insert_staff, staff_values)

# create patients table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    cnic VARCHAR(20),
    disease VARCHAR(255),
    age INT,
    address VARCHAR(255)
)
""")

# insert into patients
insert_patient = """
INSERT INTO patients(name, cnic, disease, age, address)
VALUES (%s, %s, %s, %s, %s)
"""
patient_values = ("Anwar", "33100-2372293-7", "Headache", 15, "ABC Road")
cursor.execute(insert_patient, patient_values)

# save changes
db.commit()

print("Database and tables created successfully")
print(cursor.rowcount, "record inserted.")
