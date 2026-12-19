from flask import Flask, render_template,request
app=Flask(__name__)
@app.route('/')
def index():
    return render_template("hh.html")
@app.route('/register',methods=["POST"])
def form():
    name=request.form.get("name")
    password = request.form.get("password")

    print(name,password)
    return "Вы успешно зарегистрировались"
if __name__ == '__main__':
    app.run()