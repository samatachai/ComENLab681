from flask import Flask
import datetime as dt
import pytz

tz = pytz.timezone('Asia/Bangkok')

app = Flask(__name__)

def currentTime():
   currentTime = dt.datetime.now()
#    currentTime = dt.datetime.now(tz)
   return currentTime.strftime("%Y-%m-%d %H:%M")
   
@app.route('/')
def index():
    msg = " Time is "
    return 'Hello world' + msg + currentTime()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')