from flask import Flask, render_template

# Initialize the Flask app
app = Flask(__name__)

# Define the root URL route
# This tells the server what to do when someone visits the home page ("/")
@app.route('/')
def home():
    # Render the index.html template from the 'templates' folder
    return render_template('index.html')

if __name__ == '__main__':
    # Run the app. Debug mode automatically restarts the server on code changes.
    app.run(debug=True)
