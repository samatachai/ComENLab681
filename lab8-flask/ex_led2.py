'''   https://code-maven.com/using-templates-in-flask  '''

from flask import Flask, render_template, request
 
app = Flask(__name__) 

@app.route('/')
def hello():
    return render_template('ex_led2.html')

@app.route('/led<id>', methods=['POST'])
def led(id): 
    if id=='1': 
        print(f"ID => 1 State => {request.form['led1State']}")
        return render_template('ex_led2.html', ledstate=request.form['led1State'], id='1')
    elif id=='2': 
        return render_template('ex_led2.html', ledstate=request.form['led2State'], id='2')

  
if __name__ == "__main__": 
    app.run(debug=True, host='0.0.0.0')