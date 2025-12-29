from flask import Flask, render_template, request
import pickle
import datetime

app = Flask(__name__)

# Load Model (Saved SMA Value)
model_value = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    days = int(request.form["days"])

    # Generate (Date, Prediction) pairs
    start_date = datetime.date.today()
    forecast_data = [
        (str(start_date + datetime.timedelta(days=i)), round(float(model_value), 2))
        for i in range(days)
    ]

    return render_template("index.html", prediction=forecast_data)

if __name__ == "__main__":
    app.run(debug=True)
