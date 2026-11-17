import mysql.connector


class StudentDAO:

    def connect(self):
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="@amit1999",
            database="student_db"
        )
        return con

    # Insert Student

    def insert_student(self, student):

        con = self.connect()
        cursor = con.cursor()

        query = """
        INSERT INTO students
        (name, age, course, email, phone)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            student.get_name(),
            student.get_age(),
            student.get_course(),
            student.get_email(),
            student.get_phone()
        )
