from flask import Flask, render_template, request

app = Flask(__name__)

def check_diabetes(sugar):
    if sugar < 100:
        return "Normal ✅"
    elif 100 <= sugar <= 125:
        return "Prediabetes ⚠️"
    else:
        return "Diabetes ❌"

def diet_suggestion(status):
    if "Normal" in status:
        return "Maintain healthy diet & exercise."
    elif "Prediabetes" in status:
        return "Reduce sugar, eat fiber-rich foods."
    else:
        return "Consult doctor, strict diet control."

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    diet = None

    if request.method == "POST":
        sugar = int(request.form["sugar"])
        result = check_diabetes(sugar)
        diet = diet_suggestion(result)

    return render_template("index.html", result=result, diet=diet)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
