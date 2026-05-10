from flask import Flask, render_template, request
from googletrans import Translator
from gtts import gTTS
import os

app = Flask(__name__)

translator = Translator()

LANGUAGES = {

    'en': 'English',

    'hi': 'Hindi',
    'or': 'Odia',
    'te': 'Telugu',
    'bn': 'Bengali',
    'ta': 'Tamil',
    'kn': 'Kannada',
    'ml': 'Malayalam',

    'ko': 'Korean',
    'zh-cn': 'Chinese',
    'ja': 'Japanese',

    'ru': 'Russian',
    'fr': 'French',
    'es': 'Spanish',
    'de': 'German',
    'it': 'Italian',
    'pt': 'Portuguese',

    'ar': 'Arabic',
    'tr': 'Turkish',
    'nl': 'Dutch',
    'el': 'Greek'
}

# Languages supported by gTTS
SUPPORTED_TTS = [

    'en', 'hi', 'te', 'ta', 'kn',
    'ml', 'bn', 'fr', 'es', 'de',
    'it', 'pt', 'ru', 'ja', 'ko',
    'zh-cn', 'ar', 'tr', 'nl'
]

@app.route('/', methods=['GET', 'POST'])
def index():

    translated_text = ""
    detected_language = ""

    # DEFAULT LANGUAGE
    selected_language = ""

    if request.method == 'POST':

        text = request.form['text']

        # SAVE SELECTED LANGUAGE
        selected_language = request.form['language']

        # Detect language
        detected = translator.detect(text)

        detected_language = LANGUAGES.get(
            detected.lang,
            detected.lang
        )

        # Translate text
        translated = translator.translate(
            text,
            dest=selected_language
        )

        translated_text = translated.text

        audio_path = 'static/output.mp3'

        # Remove old audio
        if os.path.exists(audio_path):
            os.remove(audio_path)

        # Generate voice only if supported
        if selected_language in SUPPORTED_TTS:

            tts = gTTS(
                text=translated_text,
                lang=selected_language
            )

            tts.save(audio_path)

    return render_template(

        'index.html',

        translated_text=translated_text,

        detected_language=detected_language,

        languages=LANGUAGES,

        selected_language=selected_language
    )

if __name__ == "__main__":

    app.run(debug=True)