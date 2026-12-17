from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({'message': 'Flask app is running'})

@app.route('/upload', methods=['POST'])
def upload_video():
    if 'video' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['video']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file:
        file.save(f"/tmp/{file.filename}")
        return jsonify({'message': 'Video uploaded successfully'})

if __name__ == '__main__':
    app.run(debug=True)
