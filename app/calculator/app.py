
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RHACM GitOps Calculator</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: #e7edf5;
            font-family: "Segoe UI", Arial, sans-serif;
            color: #202020;
        }

        .calculator {
            width: 390px;
            max-width: 95vw;
            background: #f3f3f3;
            padding: 20px;
            border: 1px solid #d5d5d5;
            border-radius: 12px;
            box-shadow: 0 8px 28px rgba(0, 0, 0, 0.16);
        }

        .header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }

        .menu-icon {
            font-size: 25px;
            color: #555;
        }

        .header h1 {
            font-size: 20px;
            font-weight: 600;
            margin: 0;
        }

        .mode {
            margin-left: auto;
            font-size: 13px;
            color: #666;
        }

        .display {
            min-height: 120px;
            padding: 12px 5px;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            align-items: flex-end;
            overflow: hidden;
        }

        #expression {
            min-height: 25px;
            font-size: 15px;
            color: #777;
        }

        #displayValue {
            width: 100%;
            text-align: right;
            font-size: 44px;
            font-weight: 600;
            white-space: nowrap;
            overflow-x: auto;
        }

        #status {
            min-height: 20px;
            font-size: 12px;
            color: #c62828;
            text-align: right;
        }

        .keypad {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 5px;
            margin-top: 10px;
        }

        button {
            height: 62px;
            border: 1px solid #e0e0e0;
            border-radius: 5px;
            background: #ffffff;
            color: #202020;
            font-family: inherit;
            font-size: 21px;
            cursor: pointer;
            transition: background 0.12s, border-color 0.12s;
        }

        button:hover {
            background: #e5e5e5;
            border-color: #c8c8c8;
        }

        button:active {
            background: #d5d5d5;
        }

        .function {
            background: #e8e8e8;
            font-size: 18px;
        }

        .operator {
            background: #e8e8e8;
            font-size: 25px;
        }

        .equals {
            background: #1769cf;
            color: white;
            border-color: #1769cf;
        }

        .equals:hover {
            background: #0758b5;
            border-color: #0758b5;
        }

        .zero {
            grid-column: span 2;
        }

        .footer {
            text-align: center;
            color: #888;
            font-size: 11px;
            margin-top: 15px;
        }

        @media (max-width: 420px) {
            .calculator {
                padding: 12px;
            }

            button {
                height: 55px;
            }

            #displayValue {
                font-size: 36px;
            }
        }
    </style>
</head>

<body>

<div class="calculator">

    <div class="header">
        <span class="menu-icon">☰</span>
        <h1>Calculator</h1>
        <span class="mode">Standard</span>
    </div>

    <div class="display">
        <div id="expression"></div>
        <div id="displayValue">0</div>
        <div id="status"></div>
    </div>

    <div class="keypad">

        <button class="function" data-action="percent">%</button>
        <button class="function" data-action="clear-entry">CE</button>
        <button class="function" data-action="clear">C</button>
        <button class="function" data-action="backspace">⌫</button>

        <button class="function" data-action="reciprocal">¹/x</button>
        <button class="function" data-action="square">x²</button>
        <button class="function" data-action="sqrt">²√x</button>
        <button class="operator" data-operator="divide">÷</button>

        <button data-digit="7">7</button>
        <button data-digit="8">8</button>
        <button data-digit="9">9</button>
        <button class="operator" data-operator="multiply">×</button>

        <button data-digit="4">4</button>
        <button data-digit="5">5</button>
        <button data-digit="6">6</button>
        <button class="operator" data-operator="subtract">−</button>

        <button data-digit="1">1</button>
        <button data-digit="2">2</button>
        <button data-digit="3">3</button>
        <button class="operator" data-operator="add">+</button>

        <button class="function" data-action="sign">±</button>
        <button class="zero" data-digit="0">0</button>
        <button data-action="decimal">.</button>
        <button class="equals" data-action="equals">=</button>

    </div>

    <div class="footer">
        RHACM GitOps Calculator
    </div>

</div>

<script>
    let currentInput = "0";
    let firstOperand = null;
    let selectedOperation = null;
    let resetNext = false;

    const display = document.getElementById("displayValue");
    const expression = document.getElementById("expression");
    const status = document.getElementById("status");

    const symbols = {
        add: "+",
        subtract: "−",
        multiply: "×",
        divide: "÷"
    };

    function render() {
        display.textContent = currentInput;
    }

    function formatNumber(value) {
        if (!Number.isFinite(value)) {
            return "Error";
        }

        return String(Number(value.toPrecision(12)));
    }

    function clearStatus() {
        status.textContent = "";
    }

    function enterDigit(value) {
        if (currentInput === "Error") clearAll();

        clearStatus();

        if (resetNext) {
            currentInput = value;
            resetNext = false;
        } else if (currentInput === "0") {
            currentInput = value;
        } else if (currentInput.length < 16) {
            currentInput += value;
        }

        render();
    }

    function enterDecimal() {
        if (currentInput === "Error") clearAll();

        clearStatus();

        if (resetNext) {
            currentInput = "0";
            resetNext = false;
        }

        if (!currentInput.includes(".")) {
            currentInput += ".";
        }

        render();
    }

    function clearEntry() {
        currentInput = "0";
        resetNext = false;
        clearStatus();
        render();
    }

    function clearAll() {
        currentInput = "0";
        firstOperand = null;
        selectedOperation = null;
        resetNext = false;
        expression.textContent = "";
        clearStatus();
        render();
    }

    function backspace() {
        clearStatus();

        if (resetNext || currentInput === "Error") {
            currentInput = "0";
            resetNext = false;
        } else if (currentInput.length > 1) {
            currentInput = currentInput.slice(0, -1);

            if (currentInput === "-") {
                currentInput = "0";
            }
        } else {
            currentInput = "0";
        }

        render();
    }

    async function chooseOperation(operation) {
        if (currentInput === "Error") return;

        clearStatus();

        if (selectedOperation && !resetNext) {
            const success = await calculateResult();
            if (!success) return;
        }

        firstOperand = Number(currentInput);
        selectedOperation = operation;
        resetNext = true;

        expression.textContent =
            currentInput + " " + symbols[operation];

        render();
    }

    async function calculateResult() {
        if (selectedOperation === null || firstOperand === null) {
            return false;
        }

        const secondOperand = Number(currentInput);
        const operation = selectedOperation;

        try {
            const response = await fetch("/calculate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    num1: firstOperand,
                    num2: secondOperand,
                    operation: operation
                })
            });

            const data = await response.json();

            if (!response.ok) {
                status.textContent = data.error || "Calculation failed";
                return false;
            }

            expression.textContent =
                firstOperand + " " +
                symbols[operation] + " " +
                secondOperand + " =";

            currentInput = formatNumber(Number(data.result));

            firstOperand = null;
            selectedOperation = null;
            resetNext = true;

            render();
            clearStatus();

            return true;

        } catch (error) {
            status.textContent = "Unable to connect to calculator service";
            return false;
        }
    }

    function unaryOperation(action) {
        if (currentInput === "Error") return;

        clearStatus();

        const value = Number(currentInput);
        let answer;

        switch (action) {
            case "percent":
                answer = value / 100;
                break;

            case "sign":
                answer = -value;
                break;

            case "square":
                answer = value * value;
                break;

            case "sqrt":
                answer = Math.sqrt(value);
                break;

            case "reciprocal":
                answer = value === 0 ? NaN : 1 / value;
                break;

            default:
                return;
        }

        if (!Number.isFinite(answer)) {
            currentInput = "Error";
            status.textContent = "Invalid mathematical operation";
        } else {
            expression.textContent = currentInput;
            currentInput = formatNumber(answer);
        }

        resetNext = true;
        render();
    }

    document.querySelectorAll("[data-digit]").forEach(button => {
        button.addEventListener("click", () => {
            enterDigit(button.dataset.digit);
        });
    });

    document.querySelectorAll("[data-operator]").forEach(button => {
        button.addEventListener("click", () => {
            chooseOperation(button.dataset.operator);
        });
    });

    document.querySelectorAll("[data-action]").forEach(button => {
        button.addEventListener("click", async () => {
            const action = button.dataset.action;

            if (action === "decimal") enterDecimal();
            else if (action === "clear") clearAll();
            else if (action === "clear-entry") clearEntry();
            else if (action === "backspace") backspace();
            else if (action === "equals") await calculateResult();
            else unaryOperation(action);
        });
    });

    document.addEventListener("keydown", async event => {
        if (/^[0-9]$/.test(event.key)) {
            enterDigit(event.key);
        } else if (event.key === ".") {
            enterDecimal();
        } else if (event.key === "+") {
            await chooseOperation("add");
        } else if (event.key === "-") {
            await chooseOperation("subtract");
        } else if (event.key === "*") {
            await chooseOperation("multiply");
        } else if (event.key === "/") {
            event.preventDefault();
            await chooseOperation("divide");
        } else if (event.key === "Enter" || event.key === "=") {
            event.preventDefault();
            await calculateResult();
        } else if (event.key === "Backspace") {
            backspace();
        } else if (event.key === "Escape") {
            clearAll();
        } else if (event.key === "%") {
            unaryOperation("percent");
        }
    });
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
