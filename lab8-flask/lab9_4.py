from flask import Flask
app = Flask(__name__)
  
@app.route('/')
def index():
   return 'Hello world'

@app.route('/add/<int:a>/<int:b>')
# @app.route('/<int:a>+<int:b>')
def add(a, b):
   ans = a + b
   return f'<H3> {a} + {b} = {ans} </H3>'

if __name__ == '__main__':
   app.run(debug=True, port=80, host='0.0.0.0')