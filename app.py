from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

posts = [
    {"title": "Welcome to My Mini Blog", "content": "This is the first post of the mini blog!"},
    {"title": "Flask is Fun", "content": "Flask makes building web apps easy and fun."}
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/posts")
def posts_view():
    return render_template("posts.html", posts=posts)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    message = ""
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message_content = request.form.get("message")
        if name and email and message_content:
            message = f"Thank you {name}, your message has been received!"
        else:
            message = "Please fill out all fields."
    return render_template("contact.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
