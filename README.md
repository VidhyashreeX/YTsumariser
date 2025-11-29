# YouTube Video Summarizer

A web application that generates concise summaries of YouTube videos using AI-powered text generation. The application extracts video transcripts and processes them through the Gemma 1B language model running locally via Ollama.

## Features

- Extract transcripts from YouTube videos
- Generate concise, readable summaries using Gemma 1B
- Simple web interface for easy interaction
- Works completely offline after initial setup
- Supports multiple YouTube URL formats

## Setup and Installation

### Prerequisites

- Python 3.8 or higher
- Ollama installed and running
- Gemma 1B model downloaded

### Installation Steps

1. Clone the repository:
   ```bash
   git clone (https://github.com/VidhyashreeX/YTsumariser)
   cd YTversion1
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up Ollama with Gemma 1B:
   ```bash
   ollama pull gemma:1b
   ```

4. Start the Ollama server (in a separate terminal):
   ```bash
   ollama serve
   ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Design Choices and Justification

### Architecture
- **Frontend**: Simple HTML/CSS interface for maximum compatibility
- **Backend**: Flask web server handling requests and processing
- **AI Model**: Gemma 1B running locally via Ollama

### Technology Stack
- **Flask**: Lightweight web framework for handling HTTP requests
- **youtube-transcript-api**: For reliable transcript extraction
- **Gemma 1B**: Lightweight yet powerful language model for summarization
- **Ollama**: Local LLM server for running models offline

### Trade-offs
- **Model Size vs. Performance**: Chose Gemma 1B for its balance between speed and quality
- **Offline First**: Prioritized local processing over cloud services for privacy
- **Simplicity**: Kept the interface minimal to focus on core functionality

## Usage

1. Open the application in your web browser
2. Paste a YouTube video URL into the input field
3. Click the "Summarize" button
4. View the generated summary

### Supported URL Formats
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`

## Challenges Faced

1. **Transcript Extraction**
   - **Challenge**: Handling different video formats and private/age-restricted content
   - **Solution**: Implemented multiple URL pattern matching and robust error handling

2. **Model Performance**
   - **Challenge**: Balancing response time with summary quality
   - **Solution**: Selected Gemma 1B for its optimal performance on consumer hardware

3. **Error Handling**
   - **Challenge**: Providing meaningful error messages for various failure cases
   - **Solution**: Implemented comprehensive error handling and user feedback

## Future Improvements

- Support for multiple languages
- Customizable summary length
- Batch processing of multiple videos
- User authentication and history
- Mobile app integration

## License

[Specify your license here]

## Acknowledgements
- [Ollama](https://ollama.ai/) for the local LLM server
- [YouTube Transcript API](https://github.com/jdepoix/youtube-transcript-api) for transcript extraction
- [Gemma](https://ai.google.dev/gemma) for the language model
