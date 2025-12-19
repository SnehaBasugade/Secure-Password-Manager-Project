from flask import Flask, render_template, request, redirect
from database import create_db, add_password, get_all_passwords
from crypto_utils import encrypt_password, decrypt_password

app = Flask(__name__)
create_db()

@app.route("/")
def index():
    data = get_all_passwords()
    decrypted_data = []
    for site, user, pwd in data:
        decrypted_data.append((site, user, decrypt_password(pwd)))
    return render_template("index.html", passwords=decrypted_data)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        website = request.form["website"]
        username = request.form["username"]
        password = request.form["password"]
        enc_pwd = encrypt_password(password)
        add_password(website, username, enc_pwd)
        return redirect("/")
    return render_template("add.html")

if __name__ == "__main__":
    app.run(debug=True)