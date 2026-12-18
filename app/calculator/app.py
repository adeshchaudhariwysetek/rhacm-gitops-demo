from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>RHACM Calculator</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2f7;
            text-align: center;
            padding: 60px;
        }
        .calculator {
            background: white;
            padding: 30px;
            border-radius: 12px;
            display: inline-block;
            box-shadow: 0 4px 12px #aaa;
        }
        input, select, button {
            padding: 12px;
            margin: 8px;
            font-size: 16px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }
        #result {
            font-size: 22px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
<div class="calculator">
    <h1>RHACM GitOps Calculator</h1>
    <input id="num1" type="number" placeholder="First number">
    <select id="operation">
        <option value="add">Addition (+)</option>
        <option value="subtract">Subtraction (-)</option>
        <option value="multiply">Multiplication (*)</option>
        <option value="divide">Division (/)</option>
    </select>
    <input id="num2" type="number" placeholder="Second number">
    <br>
    <button onclick="calculate()">Calculate</button>
    <div id="result"></div>
</div>

<script>
async function calculate() {
    const response = await fetch('/calculate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            num1: document.getElementById('num1').value,
            num2: document.getElementById('num2').value,
            operation: document.getElementById('operation').value
        })
    });

    const data = await response.json();
    document.getElementById('result').innerText =
        data.result !== undefined
        ? 'Result: ' + data.result
        : data.error;
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/healthz")
def health():
    return jsonify(status="healthy"), 200

@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        data = request.get_json()
        a = float(data["num1"])
        b = float(data["num2"])
        operation = data["operation"]

        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                return jsonify(error="Cannot divide by zero"), 400
            result = a / b
        else:
            return jsonify(error="Invalid operation"), 400

        return jsonify(result=result)

    except (ValueError, TypeError, KeyError):
        return jsonify(error="Invalid input"), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
