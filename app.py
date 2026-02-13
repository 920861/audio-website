from flask import Flask, render_template, request, send_file
from gtts import gTTS
import PyPDF2
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/convert', methods=['POST'])
def convert():
    text = request.form['text']

    if 'pdf' in request.files:
        pdf = request.files['pdf']
        if pdf.filename != "":
            reader = PyPDF2.PdfReader(pdf)
            for page in reader.pages:
                text += page.extract_text()

    tts = gTTS(text, lang='hi')
    audio_path = "output.mp3"
    tts.save(audio_path)

    return send_file(audio_path, as_attachment=True)

if __name__ == "__main__":
    app.run()
