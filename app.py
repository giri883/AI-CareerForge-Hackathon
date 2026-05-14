from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/dashboard', methods=['POST'])
def dashboard():

    name = request.form['name']
    tech = int(request.form['tech'])
    resume = int(request.form['resume'])
    communication = int(request.form['communication'])
    portfolio = int(request.form['portfolio'])

    score = (tech + resume + communication + portfolio)//4

    if score >= 80:
        level = "Expert"
        message = "🔥 You are highly interview ready!"
    elif score >= 60:
        level = "Intermediate"
        message = "⚡ Improve projects and communication."
    else:
        level = "Beginner"
        message = "🚀 Practice coding and resume building."

    return render_template(
        'dashboard.html',
        name=name,
        score=score,
        level=level,
        message=message,
        tech=tech,
        resume=resume,
        communication=communication,
        portfolio=portfolio
    )

if __name__ == '__main__':
    app.run(debug=True)