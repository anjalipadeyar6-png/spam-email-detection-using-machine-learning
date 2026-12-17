from flask import Flask, render_template, request
from model import predict_email

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    email = request.form.get("email")

    if not email or not email.strip():
        return render_template(
            "index.html",
            prediction="Please enter an email!"
        )

    result = predict_email(email)

    return render_template(
        "index.html",
        prediction=result
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)