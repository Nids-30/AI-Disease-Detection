from flask import Flask, render_template, request
from model import predict_disease, get_accuracy

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", prediction=None, accuracy=get_accuracy())

@app.route("/predict", methods=["POST"])
def predict():
    try:
        symptoms = [
            int(request.form["fever"]),
            int(request.form["cough"]),
            int(request.form["headache"]),
            int(request.form["fatigue"]),
            int(request.form["body_pain"]),
            int(request.form["nausea"]),
            int(request.form["vomiting"]),
            int(request.form["sore_throat"]),
            int(request.form["chest_pain"])
        ]

        result = predict_disease(symptoms)

        return render_template("index.html", prediction=result, accuracy=get_accuracy())

    except:
        return render_template("index.html", prediction=None, accuracy=get_accuracy())

if __name__ == "__main__":
    app.run(debug=True)