from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    input_data = {}

    if request.method == 'POST':
        date = request.form.get('date')
        pain_level = request.form.get('pain_level')
        comment = request.form.get('comment')
        
        input_data = {
            'date': date,
            'pain_level': pain_level,
            'comment': comment
        }
        message = "データを受け取りました！"
        print(f"受信データ: {input_data}")

    today = datetime.now().strftime('%Y-%m-%d')
    return render_template('index.html', today=today, message=message, data=input_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)