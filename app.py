from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route('/')
def index(): 
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    # simulate the energy data in kWh for 7 days (24 hours each)
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    usage = [round(random.uniform(5, 15), 2) for _ in days] #random usage data between 5 and 15 kWh
        
    # pass this to the dashboard template
    return render_template('dashboard.html', days=days, energy_usage=usage)

if __name__ == '__main__':
    app.run(debug=True) 
