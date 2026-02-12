from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks = [
    {"text": "Estudiar", "done": False},
    {"text": "Sacar a copo", "done": False},
    {"text": "Hacer ejercicio", "done": False}
]
@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        text = request.form["task"]
        if text.strip():
            tasks.append({
                "text": text,
                "done": False
            })
        else:
            message = "Task can't be empty"
    return render_template("index.html", message=message, tasks=tasks)

@app.route("/complete/<int:index>") #<int:index> captura numero de URL, flask lo psa como parametro index
def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
    return redirect(url_for("home"))

@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        del tasks[index]
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)