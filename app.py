from flask import Flask, request, render_template
from textblob import TextBlob

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        analysis = TextBlob(text)
        if analysis.sentiment.polarity > 0:
            result = "POSITIVE"
        elif analysis.sentiment.polarity < 0:
            result = "NEGATIVE"
        else:
            result = "NEUTRAL"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="127.0.0.1",port=5000,debug=True)