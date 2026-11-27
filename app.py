from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=["GET","POST"])
def index():
    result = None

    if request.method == "POST":
        num1 = float(request.form.get("num1", 0))
        num2 = float(request.form .get("num2", 0))
        operation = request.form.get('operation')

        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 != 0:
                result = num1 / num2
            else:
                result = 'Делить на ноль нельзя'

    return render_template("calc.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
