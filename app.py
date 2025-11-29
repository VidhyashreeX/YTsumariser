from flask import Flask, request, jsonify, render_template
from youtube_transcript_api import YouTubeTranscriptApi
import requests
import re

app = Flask(__name__)

def extract_video_id(url):
    """Extract video ID from YouTube URL"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)',
        r'youtube\.com\/embed\/([^&\n?#]+)',
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def get_transcript(video_id):
    """Fetch transcript from YouTube video"""
    try:
        # Create API instance and fetch transcript
        api = YouTubeTranscriptApi()
        transcript_obj = api.fetch(video_id, languages=['en', 'en-US', 'a.en'])
        
        # Extract text from transcript entries
        text = ' '.join([entry.text for entry in transcript_obj])
        print(f"Successfully got transcript with {len(transcript_obj)} entries")
        return text
    except Exception as e:
        print(f"Transcript error: {e}")
        return None

def summarize_with_ollama(text):
    """Send text to Ollama for summarization"""
    try:
        response = requests.post('http://localhost:11434/api/generate',
            json={
                'model': 'gemma3:1b',
                'prompt': f'Please provide a clear and concise summary of this YouTube video transcript. Write 3-5 well-structured sentences that capture the main points and key takeaways. Use simple, readable language without asterisks or special formatting:\n\n{text}',
                'stream': False
            })
        return response.json()['response']
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.json
    url = data.get('url', '')
    
    video_id = extract_video_id(url)
    if not video_id:
        return jsonify({'error': 'Invalid YouTube URL'}), 400
    
    transcript = get_transcript(video_id)
    if not transcript:
        return jsonify({'error': 'Could not fetch transcript. This video may not have captions enabled, or captions may not be available in English. Try a different video with captions.'}), 400
    
    summary = summarize_with_ollama(transcript)
    return jsonify({'summary': summary})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
