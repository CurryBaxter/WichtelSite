from flask import Flask, render_template, request, redirect, url_for, session
import random
import json
import os 


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data.json')
app = Flask(__name__)
app.secret_key = 'secret_key' # replace later

valid_users = ['Susi', 'Paul', 'Lars', 'Christus', 'Mama', 'Papa', 'Antonia', 'Felix']

# Routes will be added here

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        if username in valid_users:
            session['username'] = username
            return redirect(url_for('draw'))
        else:
            error = 'Invalid Username'
            return render_template('login.html', error=error, valid_users=valid_users)
    return render_template('login.html', valid_users=valid_users)



@app.route('/draw', methods=['GET', 'POST'])
def draw():
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))
    
    with open(DATA_FILE, 'r') as f:
        data = json.load(f)
    
    drawn_names = data['drawn_names']
    restrictions = data['restrictions']
    
    # Check if the user has already drawn a name
    if username in drawn_names:
        drawn_name = drawn_names[username]
        return render_template('result.html', drawn_name=drawn_name)
    
    # Prepare the list of names that can be drawn
    available_names = data['available_names']
    # Get the list of names the user cannot draw 
    cannot_draw = restrictions.get(username, [])
    
    
    remaining_names = [
        name for name in available_names
        if name != username
        and name not in drawn_names.values()
        and name not in cannot_draw
    ]
    
    
    if not remaining_names:
        return "Alle Namen wurden gezogen."
    
    if request.method == 'POST':
        drawn_name = random.choice(remaining_names)
        drawn_names[username] = drawn_name
        
        # Save the updated data
        with open(DATA_FILE, 'w')as f:
            json.dump(data,f)
        return render_template('result.html', drawn_name=drawn_name)
    
    return render_template('draw.html', username=username)
        

if __name__ == '__main__':
    app.run(host= '0.0.0.0', port=3000, debug=True)
