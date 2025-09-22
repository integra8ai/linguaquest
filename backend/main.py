from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import io

app = FastAPI(title="LinguaQuest Backend", description="AI Services for LinguaQuest Mobile App")

# Add CORS middleware to allow requests from Flutter app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your Flutter app's domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to LinguaQuest Backend"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/image-to-text")
async def image_to_text(file: UploadFile = File(...)):
    """
    Extract text from an uploaded image using TrOCR.
    Note: This is a placeholder implementation. In production, this would use actual ML models.
    """
    try:
        # Read the uploaded file
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')

        # Placeholder: In production, this would use TrOCR or similar model
        # For now, return a sample response
        sample_text = "This is a sample text extracted from the image. In production, this would use OCR/ML models."

        return {"text": sample_text}
    except Exception as e:
        return {"error": str(e)}

@app.post("/document-qa")
async def document_qa(question: str = Form(...), file: UploadFile = File(...)):
    """
    Answer questions about a document (image of text).
    Note: This is a placeholder implementation. In production, this would use actual ML models.
    """
    try:
        # Read the uploaded file
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')

        # Placeholder: In production, this would use Document QA pipeline
        # For now, return a sample response based on the question
        sample_answers = {
            "what is this": "This appears to be a document or text content.",
            "what language": "The text appears to be in English.",
            "how many words": "This is a sample document with approximately 20 words.",
        }

        answer = sample_answers.get(question.lower(), f"I cannot determine the answer to '{question}' from the document.")

        return {"answer": answer}
    except Exception as e:
        return {"error": str(e)}

@app.post("/translate")
async def translate(text: str = Form(...), target_language: str = Form("fr")):
    """
    Translate text to target language.
    Note: This is a placeholder implementation. In production, this would use actual translation models.
    """
    try:
        # Placeholder: In production, this would use Helsinki-NLP/opus-mt models
        translations = {
            "en": {
                "fr": "Bonjour le monde",  # Hello world
                "es": "Hola mundo",       # Hello world
                "de": "Hallo Welt",       # Hello world
            }
        }

        # Simple translation mapping (in production, use actual ML models)
        if text.lower() == "hello world":
            translated_text = translations.get("en", {}).get(target_language, text)
        else:
            translated_text = f"[{text}] - Translated to {target_language}"

        return {
            "original_text": text,
            "translated_text": translated_text,
            "target_language": target_language
        }
    except Exception as e:
        return {"error": str(e)}

@app.post("/cultural-qa")
async def cultural_qa(question: str = Form(...)):
    """
    Answer cultural questions.
    Note: This is a placeholder implementation. In production, this would use actual ML models.
    """
    try:
        # Placeholder: In production, this would use QA models
        cultural_responses = {
            "how to greet in japan": "In Japan, you typically bow when greeting someone. A slight bow with hands at your sides is appropriate for most situations.",
            "what is polite in japan": "In Japan, it's polite to remove your shoes when entering someone's home, say 'itadakimasu' before eating, and 'gochisousama deshita' after finishing a meal.",
            "how to say thank you": "The most common way to say thank you in Japanese is 'arigatou gozaimasu' (ありがとうございます).",
        }

        response = cultural_responses.get(question.lower(), f"I'm not sure about '{question}'. This would be answered by a cultural knowledge model in production.")

        return {"answer": response}
    except Exception as e:
        return {"error": str(e)}

@app.post("/speech-to-text")
async def speech_to_text(file: UploadFile = File(...)):
    """
    Convert speech audio to text.
    Note: This is a placeholder implementation. In production, this would use actual speech recognition models.
    """
    try:
        # Read the uploaded audio file
        audio_data = await file.read()

        # Placeholder: In production, this would use Whisper or similar model
        sample_text = "This is sample text from the audio. In production, this would use speech recognition."

        return {"text": sample_text}
    except Exception as e:
        return {"error": str(e)}

@app.post("/text-to-speech")
async def text_to_speech(text: str = Form(...), language: str = Form("en")):
    """
    Convert text to speech audio.
    Note: This is a placeholder implementation. In production, this would generate actual audio.
    """
    try:
        # Placeholder: In production, this would use TTS models like Tacotron or similar
        return {
            "message": f"Text-to-speech conversion requested for: '{text}' in language: {language}",
            "note": "In production, this would return actual audio data"
        }
    except Exception as e:
        return {"error": str(e)}