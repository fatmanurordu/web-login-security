from flask import Flask, request, render_template_string
import time

app = Flask(__name__)

correct_username = "admin"
correct_password = "1234"

attempts = {}
MAX_ATTEMPTS = 5

HTML = """
<form method="POST">
  Username: <input name="username"><br>
  Password: <input name="password" type="password"><br>
  <input type="submit">
</form>
<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    ip = request.remote_addr

    if ip not in attempts:
        attempts[ip] = 0

    message = ""

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == correct_username and password == correct_password:
            attempts[ip] = 0
            message = "Login successful!"
        else:
            attempts[ip] += 1
            message = f"Failed attempt: {attempts[ip]}"

            time.sleep(attempts[ip])

            if attempts[ip] >= MAX_ATTEMPTS:
                message = "IP blocked!"

    return render_template_string(HTML, message=message)

if __name__ == "__main__":
    app.run(debug=True)