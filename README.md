# Nova AI

A simple AI assistant with two features:
- **Chat**: answers questions and gives information (powered by Claude)
- **Make image**: creates pictures from a text description (powered by OpenAI)

## Setup

1. Install Python 3.10 or newer.
2. Open a terminal in this folder and create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   ```
3. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and paste in your API keys.
5. Run the app:
   ```
   python app.py
   ```
6. Open http://localhost:5000 in your browser.

## Getting API keys
- Chat: create a key at https://console.anthropic.com
- Images: create a key at https://platform.openai.com/api-keys (image generation is billed per image)

## Customizing
- Change the personality in `SYSTEM_PROMPT` inside `app.py`.
- Change the models with `CHAT_MODEL` and `IMAGE_MODEL` in `.env`.
- Edit `templates/index.html` to change the look.

## Notes
- Keys are read on the server only. They are never sent to the browser.
- Chat history lives in the browser tab and is lost when you reload the page.
- For production use, add user login and rate limiting before public deployment.
