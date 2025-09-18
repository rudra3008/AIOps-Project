from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    """This function now renders the HTML page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """This endpoint remains the same for your AI model."""
    data = request.get_json()
    try:
        number = data['number']
        if int(number) > 50:
            prediction = 'High Risk'
        else:
            prediction = 'Low Risk'
        return jsonify({'prediction': prediction})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)