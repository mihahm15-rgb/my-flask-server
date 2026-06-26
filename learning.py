from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "মোবাইল থেকে পিসি  hসার্ভার helloকানেক্ট হয়েছে! সাকসেস!"

if __name__ == '__main__':
    # আপনার কম্পিউটারের নেটওয়ার্কে সার্ভারটি চালু করবে
    app.run(host='0.0.0.0', port=5000)