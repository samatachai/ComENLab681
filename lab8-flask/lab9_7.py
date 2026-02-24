from flask import Flask, render_template
 
app = Flask(__name__) 

@app.route('/')
def index2(): 
   return render_template('index2.html')

@app.route('/hello/<username>')
def index(username):
   title_name = 'Lab 9_7'
   return render_template('hello.html', name=username, title=title_name)
    
if __name__ == '__main__':
   app.run(debug=True, port=80, host='0.0.0.0')