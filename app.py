from flask import Flask, render_template_string, request
from model import predict_news

app = Flask(__name__)

# Load HTML from file
with open("index.html", "r") as f:
    html_template = f.read()

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        user_text = request.form["news"]
        result = predict_news(user_text)

    return render_template_string(html_template, result=result)

if __name__ == "__main__":
    app.run(debug=True)
