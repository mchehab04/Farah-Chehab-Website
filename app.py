from flask import Flask, render_template

create_app = Flask(__name__)

@create_app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    create_app.run(debug=True)