from flask import Flask, render_template

app = Flask(__name__)

@app.route('/users')
def user_list():
    users = ['Alice', 'Bob', 'Charlie', 'David']
    return render_template('users.html', users=users)

if __name__ == '__main__':
    app.run(debug=True)