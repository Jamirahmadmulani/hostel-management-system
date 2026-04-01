from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost/hostel_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# ORM Model
class Student(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    room_no = db.Column(db.String(20))
    fees = db.Column(db.Integer)


# Create tables
with app.app_context():
    db.create_all()


# Home Page
@app.route('/')
def index():
    return render_template('index.html')


# Add Student
@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        student = Student(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone'],
            room_no=request.form['room_no'],
            fees=request.form['fees']
        )

        db.session.add(student)
        db.session.commit()

        return redirect(url_for('students'))

    return render_template('add_student.html')


# View Students
@app.route('/students')
def students():

    students = Student.query.all()

    return render_template('view_students.html', students=students)


# Delete Student
@app.route('/delete/<int:id>')
def delete_student(id):

    student = Student.query.get_or_404(id)

    db.session.delete(student)
    db.session.commit()

    return redirect(url_for('students'))


# Edit Student
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):

    student = Student.query.get_or_404(id)

    if request.method == 'POST':

        student.name = request.form['name']
        student.email = request.form['email']
        student.phone = request.form['phone']
        student.room_no = request.form['room_no']
        student.fees = request.form['fees']

        db.session.commit()

        return redirect(url_for('students'))

    return render_template('edit_student.html', student=student)


if __name__ == '__main__':
    app.run(debug=True)