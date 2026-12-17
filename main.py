from flask import Flask, request, jsonify
import os
from moviepy.editor import VideoFileClip
import openai

app = Flask(__name__)
UPLOAD_FOLDER = '/tmp'
client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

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
        audio_path = f"/tmp/{file.filename.split('.')[0]}.mp3"
        clip.audio.write_audiofile(audio_path)
        
        with open(audio_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1", 
                file=audio_file
            )
        
        return jsonify({'message': 'Audio processed', 'transcript': transcript.text})

if __name__ == '__main__':
    app.run(debug=True)
