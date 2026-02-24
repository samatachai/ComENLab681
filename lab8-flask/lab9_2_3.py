from flask import Flask
import datetime as dt
import pytz
tz = pytz.timezone('Asia/Bangkok')

app = Flask(__name__)

def currentTime():
   currentTime = dt.datetime.now(tz)
   return currentTime.strftime("%Y-%m-%d %H:%M")
   
def add(a, b):
    return a+b

@app.route('/')
def index():
    msg = " Time is "
    sum = str(add(1,2))
    return 'Hello world' + msg + currentTime() + '</br> SUM = ' + sum

if __name__ == '__main__':
    app.run(debug=True, port=80, host='0.0.0.0')