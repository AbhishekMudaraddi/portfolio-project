from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Configure static folder
app.static_folder = 'static'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/contact', methods=['POST'])
def contact():
    # Get form data
    name = request.form.get('name')
    email = request.form.get('email')
    subject = request.form.get('subject')
    message = request.form.get('message')
    
    # Here you would normally process the form data
    # For example, send an email or save to a database
    
    # For demo purposes, we'll just return a success response
    return jsonify({
        'status': 'success',
        'message': 'Thank you for your message! We will get back to you soon.'
    })

if __name__ == '__main__':
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000)