from flask import Flask
from flask_cors import CORS
from controllers.page_controller import page  # Import the blueprint
from controllers.docs_controller import docs  # Import the blueprint

# Create an instance of the Flask app
app = Flask(__name__)
CORS(app)

# Register the blueprint with the app
app.register_blueprint(page)
app.register_blueprint(docs)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>AIDocMaker API</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .endpoint { background: #f5f5f5; padding: 15px; margin: 15px 0; border-left: 4px solid #007cba; border-radius: 5px; }
            button { padding: 10px 20px; background: #007cba; color: white; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #005a87; }
            #result { margin-top: 20px; padding: 15px; background: #f9f9f9; border-radius: 5px; }
        </style>
    </head>
    <body>
        <h1>🚀 AIDocMaker API</h1>
        <p>Application is running successfully! Docker deployment works! ✅</p>
        
        <h2>Available Endpoints:</h2>
        
        <div class="endpoint">
            <strong>POST /getdata</strong> - Main AI endpoint<br>
            <em>Body: {"instructions": "your instructions", "background": "optional background"}</em>
        </div>
        
        <div class="endpoint">
            <strong>POST /saveContent</strong> - Save content<br>
            <em>Body: {"content": "your content"}</em>
        </div>
        
        <div class="endpoint">
            <strong>GET /generate-docx</strong> - Generate Word document<br>
            <em>Returns: .docx file</em>
        </div>
        
        <h3>Test the API:</h3>
        <button onclick="testAPI()">Test /getdata with POST</button>
        <div id="result"></div>
        
        <script>
        async function testAPI() {
            try {
                const response = await fetch('/getdata', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        instructions: "Explain Python functions",
                        background: "For beginner programmers"
                    })
                });
                const data = await response.json();
                document.getElementById('result').innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            } catch (error) {
                document.getElementById('result').innerHTML = 'Error: ' + error;
            }
        }
        </script>
    </body>
    </html>
    '''

# Run the app
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
