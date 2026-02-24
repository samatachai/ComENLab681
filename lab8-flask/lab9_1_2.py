from flask import Flask

app = Flask(__name__)
msg = 'CPE RMUTT'

@app.route('/')
def index():
    # return 'Hello world' + ' ' + msg 
    return f'Hello world  + {msg}' 

if __name__ == '__main__':
    app.run(debug=True, port=80, host='0.0.0.0')