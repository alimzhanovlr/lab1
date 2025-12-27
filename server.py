from flask import Flask, render_template, request
import time

app = Flask(__name__)

@app.route("/")
def resume():
    return render_template(
        "resume.html",
        user_agent=request.headers.get("User-Agent"),
        server_time=time.strftime("%Y-%m-%d %H:%M:%S")
    )

@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
