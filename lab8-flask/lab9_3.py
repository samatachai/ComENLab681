from flask import Flask
app = Flask(__name__)
  
@app.route('/')
def index():
   return 'Hello world'

@app.route('/post/<int:id>')
def show_post(id):
   return f'This post has the {id}'

@app.route('/user/<username>')
def show_user(username):
   return f'This post has the {username}'

if __name__ == '__main__':
   app.run(debug=True, port=80, host='0.0.0.0')