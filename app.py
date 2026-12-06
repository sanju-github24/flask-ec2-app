from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to DevOps Lab! Flask app is running."

@app.route('/hello')
def hello():
    return "Welcome to github lab"

@app.route('/health')
def health():
    return {"status": "healthy"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
