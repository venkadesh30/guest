from flask import Flask, render_template, request, redirect, url_for
import datetime

app = Flask(__name__)

# Store messages in memory (simple list)
messages = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        message = request.form['message']
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        
        # Add new message
        messages.append({
            'name': name,
            'message': message,
            'time': timestamp
        })
    
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=True)
