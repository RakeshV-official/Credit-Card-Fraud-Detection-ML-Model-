from flask import Flask, render_template, request
import pickle

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        amount = float(request.form["amount"])
        location = int(request.form["location"])
        large = int(request.form["large"])

        data = [[amount, location, large]]
        prediction = model.predict(data)[0]

        if prediction == 1:
            result = "Fraud Detected ❌"
        else:
            result = "Transaction Safe ✅"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
