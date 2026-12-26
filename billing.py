from flask import Flask, render_template,request
import sqlite3
app=Flask(__name__)



@app.route('/')
def index():
    return render_template("hh.html")


@app.route('/register',methods=["POST"])
def form():
    con = sqlite3.connect("usdaud.db")
    cor = con.cursor()

    name=request.form.get("email")
    password = request.form.get("password")
    cor.execute(f'INSERT INTO users (login, password) VALUES ( "{name}", "{password}" )')
    con.commit()
    print(name,password)

@app.route('/signin', methods=["POST"])
def login_form():
    con = sqlite3.connect("usdaud.db")
    cor = con.cursor()
    name=request.form.get("email")
    password = request.form.get("password")
    cor.execute(f'SELECT * FROM users WHERE login ={name} AND password = {password}')
    con.commit()
#     for i in cor.execute("SELECT * FROM users"):
#         print(i)
#     return render_template("123.html")
# if __name__ == '__main__':
#     app.run()
#
# con = sqlite3.connect("usdaud.db")
# cor= con.cursor()
# for i in cor.execute("SELECT * FROM users"):
#     print(i)