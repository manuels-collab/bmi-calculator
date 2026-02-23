from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/", methods=['GET', 'POST'])
def index():
    bmi = None
    category = None
    if request.method == 'POST':
        try:
            weight = float(request.form['weight'])
            height = float(request.form['height']) / 100

            bmi = round(weight / (height ** 2), 2)

            if bmi < 18.5:
                category = 'underweight'
            elif 18.5 <= bmi < 25:
                category = 'Normal weight'
            elif 25 <= bmi < 30:
                category = 'Overweight'
            else:
                category = 'Obese'
        except:
            bmi = None

    return render_template("index.html", bmi=bmi, category=category)


if __name__ == '__main__':
    app.run(debug=True)