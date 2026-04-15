from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    a = float(data['a'])
    b = float(data['b'])
    op = data['op']
    
    if op == "add":
        result = a + b
    elif op == "sub":
        result = a - b
    elif op == "mul":
        result = a * b
    elif op == "div":
        result = a / b
    
    return jsonify({"result": result})

app.run(host='0.0.0.0', port=9999)