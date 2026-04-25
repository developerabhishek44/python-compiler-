from flask import Flask, send_from_directory, request
import sys
import io
import traceback

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    code = ""
    output = "Welcome to Abhi Python Compiler! (Mobile)\nWrite your Python code above and click Run."

    output_class = 'output'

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
                output_class = 'output error'

            sys.stdout = old_stdout
            output = result

        elif action == 'clear':
            code = ""
            output = "Cleared! (Trash)"

    # Read the HTML file and replace placeholders
    with open('pwa_app.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    html_content = html_content.replace('{{code}}', code)
    html_content = html_content.replace('{{output_class}}', output_class)
    html_content = html_content.replace('{{output}}', output.replace('\n', '<br>'))
    
    return html_content

@app.route('/<path:filename>')
def serve_file(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    print("Starting Abhi Python Compiler Web Server...")
    print("Open http://localhost:5001 in your browser")
    print("Or access from phone: http://YOUR_IP:5001")
    app.run(host='0.0.0.0', port=5001, debug=True)