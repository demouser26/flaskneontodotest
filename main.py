from flask import Flask, render_template, request, redirect, url_for
from models import Todo

app = Flask(__name__)

@app.route("/")
def homepage():
    # Barcha todolarni id bo'yicha teskari tartibda (eng yangisi birinchi) olamiz
    todos = Todo.select().order_by(Todo.id.desc())
    return render_template("index.html", todos=todos)

@app.route("/add", methods=["POST"])
def add_todo():
    # Formadan 'title' ni qabul qilib olamiz
    title = request.form.get("title")
    if title:
        Todo.create(title=title)
    return redirect(url_for("homepage"))

@app.route("/toggle/<int:todo_id>")
def toggle_todo(todo_id):
    # Vazifa holatini bajarildi/bajarilmadi qilib o'zgartirish
    todo = Todo.get_or_none(Todo.id == todo_id)
    if todo:
        todo.completed = not todo.completed
        todo.save()
    return redirect(url_for("homepage"))

@app.route("/delete/<int:todo_id>")
def delete_todo(todo_id):
    # Vazifani o'chirish
    todo = Todo.get_or_none(Todo.id == todo_id)
    if todo:
        todo.delete_instance()
    return redirect(url_for("homepage"))

# if __name__ == "__main__":
#     app.run(debug=True)