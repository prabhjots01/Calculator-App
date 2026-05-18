from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")

    try:
        allowed = {
            "__builtins__": {},
            "sqrt": math.sqrt,
            "pi": math.pi,
            "e": math.e,
            "abs": abs,
            "round": round,
            "pow": pow
        }
        result = eval(expression, allowed)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return jsonify({"result": str(result), "error": None})

    except ZeroDivisionError:
        return jsonify({"result": None, "error": "Cannot divide by zero"})
    except Exception:
        return jsonify({"result": None, "error": "Invalid expression"})

if __name__ == "__main__":
    app.run(debug=True)
