from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# الصفحة الرئيسية
@app.route('/')
def home():
    return render_template("index.html")

# اختيار الفرع
@app.route('/branches')
def branches():
    return render_template("branches.html")

# الاقسام داخل كل فرع
@app.route('/branch/<name>')
def branch(name):
    return render_template("sections.html", branch=name)

# الأكاديميات
@app.route('/academies/<branch>')
def academies(branch):
    return render_template("academies.html", branch=branch)

# حجز الملعب
@app.route('/booking/<branch>', methods=["GET", "POST"])
def booking(branch):
    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        date = request.form.get("date")
        time = request.form.get("time")
        return render_template("booking_success.html", name=name, date=date, time=time, branch=branch)
    return render_template("booking.html", branch=branch)

# الحفلات
@app.route('/events/<branch>')
def events(branch):
    return render_template("events.html", branch=branch)

if __name__ == "__main__":
    app.run(debug=True)
