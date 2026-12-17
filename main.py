from flask import Flask, request, jsonify
import os
from moviepy.editor import VideoFileClip

app = Flask(__name__)

UPLOAD_FOLDER = '/tmp'

@app.route('/')
def home():
    return jsonify({'message': 'Flask app is running'})

@app.route('/process', methods=['POST'])
def process_video():
    if 'video' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    file = request.files['video']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        clip = VideoFileClip(filepath)
        clip.audio.write_audiofile(f"/tmp/{file.filename.split('.')[0]}.mp3")
        return jsonify({'message': 'Audio extracted successfully'})

if __name__ == '__main__':
    app.run(debug=True)
