from flask import Flask, jsonify, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import os,subprocess

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///project.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    desc = db.Column(db.String(800), nullable=False)
    time = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"{self.sno}-{self.title}"

@app.route('/')
def temp():
    allTodo = Todo.query.all()
    return render_template('index.html', allTodo = allTodo)

@app.route('/add', methods=['POST','GET'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['desc']
        todo = Todo(title=title, desc=desc)
        db.session.add(todo)
        db.session.commit()

        return redirect('/')
    
    return render_template('index.html', todo=todo)

@app.route('/delete/<int:sno>')
def delete(sno):
    todo = Todo.query.filter_by(sno=sno).first()

    if todo:
        db.session.delete(todo)
        db.session.commit()

    return redirect('/')

@app.route('/update/<int:sno>', methods=['GET','POST'])
def update(sno):
    todo = Todo.query.filter_by(sno=sno).first()

    if request.method == 'POST':
        todo.title = request.form['title']
        todo.desc = request.form['desc']
        db.session.commit()

        return redirect('/')
    return render_template('update.html', todo=todo)

@app.template_filter('ist')
def ist_time(dt):
    if dt.tzinfo is None:
        # assuming UTC
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(ZoneInfo("Asia/Kolkata")).strftime('%d %b %Y, %H:%M')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        subprocess.Popen([
            "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
            "--new-window",
            "http://127.0.0.1:5000"
        ])
    app.run(debug=True)