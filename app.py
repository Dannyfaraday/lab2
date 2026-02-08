#!/usr/bin/env python3
"""
Simple Flask Web Application for CI/CD Lab
Student: st7
"""

from flask import Flask, render_template_string, request
import os

app = Flask(__name__)

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ST7 Calculator App</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            max-width: 500px;
            width: 100%;
        }
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 10px;
        }
        .subtitle {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            color: #555;
            font-weight: bold;
        }
        input[type="number"] {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            box-sizing: border-box;
            transition: border-color 0.3s;
        }
        input[type="number"]:focus {
            outline: none;
            border-color: #667eea;
        }
        button {
            width: 100%;
            padding: 12px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: transform 0.2s;
        }
        button:hover {
            transform: translateY(-2px);
        }
        .result {
            margin-top: 30px;
            padding: 20px;
            background: #f0f7ff;
            border-left: 4px solid #667eea;
            border-radius: 8px;
        }
        .result h2 {
            margin: 0 0 10px 0;
            color: #333;
        }
        .result p {
            margin: 5px 0;
            color: #555;
            font-size: 18px;
        }
        .version {
            text-align: center;
            margin-top: 20px;
            color: #999;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🧮 ST7 Calculator</h1>
        <p class="subtitle">Simple Addition Web App</p>
        
        <form method="POST">
            <div class="form-group">
                <label for="num1">First Number:</label>
                <input type="number" id="num1" name="num1" step="any" required value="{{ num1 }}">
            </div>
            
            <div class="form-group">
                <label for="num2">Second Number:</label>
                <input type="number" id="num2" name="num2" step="any" required value="{{ num2 }}">
            </div>
            
            <button type="submit">Calculate Sum</button>
        </form>
        
        {% if result is not none %}
        <div class="result">
            <h2>Result</h2>
            <p><strong>{{ num1 }}</strong> + <strong>{{ num2 }}</strong> = <strong>{{ result }}</strong></p>
        </div>
        {% endif %}
        
        <p class="version">Version: {{ version }} | Deployed via CI/CD</p>
    </div>
</body>
</html>
'''

def add_numbers(a, b):
    """Add two numbers and return the result."""
    return float(a) + float(b)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    """Main calculator route."""
    num1 = ''
    num2 = ''
    result = None
    
    if request.method == 'POST':
        try:
            num1 = request.form.get('num1', '')
            num2 = request.form.get('num2', '')
            result = add_numbers(num1, num2)
        except (ValueError, TypeError):
            result = 'Error: Invalid input'
    
    version = os.environ.get('APP_VERSION', '1.0.0')
    
    return render_template_string(
        HTML_TEMPLATE,
        num1=num1,
        num2=num2,
        result=result,
        version=version
    )

@app.route('/health')
def health():
    """Health check endpoint."""
    return {'status': 'healthy', 'app': 'st7-calculator'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
