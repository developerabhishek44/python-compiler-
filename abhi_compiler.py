from flask import Flask, render_template_string, request
import sys
import io
import traceback

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Abhi Python Compiler (Mobile)</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: 'Courier New', monospace;
            background: #1e1e1e;
            color: white;
            margin: 0;
            padding: 20px;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
        }
        h1 {
            text-align: center;
            color: #007acc;
        }
        textarea {
            width: 100%;
            height: 300px;
            background: #252526;
            color: white;
            border: 1px solid #333;
            padding: 10px;
            font-size: 14px;
            font-family: 'Courier New', monospace;
        }
        button {
            background: #007acc;
            color: white;
            border: none;
            padding: 10px 20px;
            margin: 10px 5px;
            cursor: pointer;
            border-radius: 5px;
        }
        button:hover {
            background: #005999;
        }
        .output {
            background: black;
            color: lime;
            padding: 10px;
            border: 1px solid #333;
            white-space: pre-wrap;
            min-height: 150px;
            font-family: 'Courier New', monospace;
        }
        .buttons {
            text-align: center;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Python Abhi Python Compiler</h1>

        <form method="post">
            <div class="buttons">
                <button type="submit" name="action" value="run">▶ Run Code</button>
                <button type="submit" name="action" value="clear">Clear</button>
            </div>

            <h3>Code Editor:</h3>
            <textarea name="code" placeholder="Write your Python code here...">{{ code }}</textarea>

            <h3>Output:</h3>
            <div class="output">{{ output }}</div>
        </form>
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    code = ""
    output = "Welcome to Abhi Python Compiler! (Mobile)\nWrite your Python code above and click Run."

    if request.method == 'POST':
        code = request.form.get('code', '')
        action = request.form.get('action', '')

        if action == 'run' and code.strip():
            # Capture stdout
            old_stdout = sys.stdout
            sys.stdout = io.StringIO()

            try:
                exec(code)
                result = sys.stdout.getvalue()
                if not result:
                    result = "Code executed successfully! (Success)"
            except Exception:
                result = "Error:\n" + traceback.format_exc()

            sys.stdout = old_stdout
            output = result

        elif action == 'clear':
            code = ""
            output = "Cleared! (Trash)"

    return render_template_string(HTML_TEMPLATE, code=code, output=output)

if __name__ == '__main__':
    print("Starting Abhi Python Compiler Web App...")
    print("Open http://localhost:5000 in your browser")
    print("Or access from phone: http://YOUR_IP:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)