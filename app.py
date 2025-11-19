from flask import Flask, render_template

app = Flask(__name__)

# sample student data
students = [
    {"id": 1, "name": "Karan Singh", "course": "BCA", "sem": 4, "grade": "A+"},
    {"id": 2, "name": "Daniyal Sayyed", "course": "BCA", "sem": 4, "grade": "A"},
    {"id": 3, "name": "Vinit Jolhe", "course": "BCA", "sem": 4, "grade": "B+"},
    {"id": 4, "name": "Nikhil Anshilkar", "course": "BCA", "sem": 4, "grade": "B"},
]

@app.route("/")
def home():
    return render_template("index.html", students=students)

if __name__ == "__main__":
    # host 0.0.0.0 so Docker container can expose it
    app.run(host="0.0.0.0", port=5000, debug=True)
