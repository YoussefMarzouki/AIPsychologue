import os
import librosa
import numpy as np
import tensorflow as tf
from transformers import pipeline
import whisper
import requests
import json
from flask import Flask, request, jsonify
from pymongo import MongoClient

# --- MongoDB Configuration ---
MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "PsychoDB"
COLLECTION_NAME = "Methods"

# --- Module 0: MongoDB Client ---
class MongoDBClient:
    def __init__(self, uri, db_name, collection_name):
        # Initialiser la connexion à MongoDB
        self.client = MongoClient(uri)
        self.db = self.client[db_name]
        self.collection = self.db[collection_name]
    
    def fetch_methods_document(self):
        # Récupère le premier (et unique) document de méthodes psychologiques.
        # Note: Assumes the data was inserted as a single document as per the previous step.
        return self.collection.find_one({})
# Module 1: Voice Emotion Analyzer
class CustomEmotionAnalyzer:
    def __init__(self):
        self.emotionclassifier = self.load_custom_emotion_model()
        self.whispermodel = whisper.load_model("base")
        self.sentimentanalyzer = pipeline(
            "sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment"
        )
        self.emotions=[
            "tristesse", "colère", "peur", "anxiété"
        ]
    
    def load_custom_emotion_model(self):
        model = tf.keras.models.Sequential([
            tf.keras.layers.Dense(256, activation='relu', input_shape=(40,)),
            tf.keras.layers.Dropout(0.3),
            tf.keras.layers.Dense(128, activation='relu'),
            tf.keras.layers.Dropout(0.3),
            tf.keras.layers.Dense(64, activation='relu'),
            tf.keras.layers.Dense(5, activation='softmax')
        ])
        model.load_weights("models/emotionclassifierweights.h5")
        return model
    
    def extract_audio_features(self, audiopath):
        y, sr = librosa.load(audiopath, duration=30)
        mfcc = np.mean(librosa.feature.mfcc(y, sr, n_mfcc=40).T, axis=0)
        pitches, magnitudes = librosa.piptrack(y, sr)
        pitch = np.mean(pitches[pitches > 0]) if len(pitches[pitches > 0]) > 0 else 0
        rms = np.mean(librosa.feature.rms(y))
        tempo, _ = librosa.beat.beat_track(y, sr)
        return {
            "mfcc": mfcc,
            "pitch": float(pitch),
            "intensity": float(rms),
            "tempo": float(tempo)
        }
    
    def classify_emotion(self, audio_features):
        mfcc = audio_features["mfcc"].reshape(1, -1)
        predictions = self.emotionclassifier.predict(mfcc, verbose=0)
        emotion_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][emotion_idx])
        emotion = self.emotions[emotion_idx]
        return emotion, confidence, predictions[0]
    
    def transcribe_audio(self, audiopath):
        result = self.whispermodel.transcribe(audiopath, language='fr')
        return result['text']
    
    def analyze_content(self, transcription):
        sentiment = self.sentimentanalyzer(transcription)
        return sentiment
    
    def analyze(self, audiopath):
        features = self.extract_audio_features(audiopath)
        emotion, confidence, scores = self.classify_emotion(features)
        transcription = self.transcribe_audio(audiopath)
        sentiment = self.analyze_content(transcription)
        return {
            "emotion": emotion,
            "confidence": confidence,
            "scores": scores,
            "transcription": transcription,
            "features": features,
            "sentiment": sentiment
        }







# Module 3: Response Generator
class ResponseGenerator:
    def __init__(self, mongo_client, model_name="gpt-4", openai_api_key=None): 
        self.model_name = model_name
        self.openai_api_key = openai_api_key
        self.ollama_url = "http://localhost:11434/api/generate"
        self.mongo_client = mongo_client
        # CALL THE METHOD ON THE INSTANCE
        self.psychological_methods = self.mongo_client.fetch_methods_document() 
        # Handle case where the document is not found
        if self.psychological_methods is None:
            print("WARNING: Methods document not found in MongoDB. Responses may lack specific techniques.")
            self.psychological_methods = {}
    
    def get_methods_for_emotion(self, emotion, usertype):
        # Fetch the root document from MongoDB, skipping the '_id' field
        methods_doc = self.psychological_methods.copy()
        methods_doc.pop('_id', None)
        
        # Navigate the dictionary based on the detected emotion and user type
        methods_by_emotion = methods_doc.get(emotion.lower(), {})
        return methods_by_emotion.get(usertype, [])
    
    def build_prompt(self, emotion, transcription, methods, history, usertype):
        history_context = ""
        if history:
            for msg in history[-3:]:
                history_context += f"- {msg['date']}: {msg['transcription']} (emotion: {msg['emotion']})\n"
        
        methods_text = "\n".join(
            [f"{i+1}. {m['nom']}: {m.get('description','')}" for i, m in enumerate(methods[:2])]
        )
        
        prompt = (
            f"Tu es un psychologue virtuel spécialisé en Thérapie Cognitivo-Comportementale (TCC).\n"
            f"Emotion détectée: {emotion}\n"
            f"Message utilisateur: {transcription}\n"
            f"Historique récent:\n{history_context}\n"
            f"Techniques disponibles:\n{methods_text}\n"
            f"Génère une réponse empathique qui valide l'émotion, fait le lien avec l'historique, propose "
            f"1-2 techniques adaptées avec instructions claires, et encourage l'utilisateur.\n"
            f"Ne diagnostique jamais un trouble psychiatrique.\n"
            f"Réponds en français."
        )
        return prompt
    
    def call_local_llm(self, prompt):
        payload = {"model": "mistral-7b", "prompt": prompt, "temperature": 0.7, "max_tokens": 300}
        try:
            response = requests.post(self.ollama_url, json=payload, timeout=10) # Added timeout
            response.raise_for_status()
            # Ollama streaming response handling
            full_response = ""
            for line in response.iter_lines():
                if line:
                    chunk = json.loads(line)
                    full_response += chunk.get("response", "")
                    if chunk.get("done"):
                        break
            return full_response.strip()
        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de l'appel au modèle local: {e}")
            return "Je suis désolé, je n'arrive pas à contacter mon cerveau en ce moment. Peux-tu reformuler ?"
    
    def generate_response(self, analysis_result, usertype, conversation_history):
        emotion = analysis_result["emotion"]
        transcription = analysis_result["transcription"]
        methods = self.get_methods_for_emotion(emotion, usertype)
        prompt = self.build_prompt(emotion, transcription, methods, conversation_history, usertype)
        response_text = self.call_local_llm(prompt)
        return response_text, methods

# Example: API endpoint using Flask


app = Flask(__name__)
emotion_analyzer = CustomEmotionAnalyzer()
mongo_client = MongoDBClient(MONGO_URI, DATABASE_NAME, COLLECTION_NAME)
response_generator = ResponseGenerator()

@app.route("/analyze-audio", methods=["POST"])
def analyze_audio():
    data = request.json
    audiopath = data.get("audioPath")
    usertype = data.get("userType", "gratuit")  # 'gratuit' or 'premium'
    conversation_history = data.get("conversationHistory", [])
    
    try:
        if not audiopath or not os.path.exists(audiopath):
             return jsonify({"error": "Audio file not found or path is invalid."}), 400
             
        analysis_result = emotion_analyzer.analyze(audiopath)
        response_text, methods_used = response_generator.generate_response(analysis_result, usertype, conversation_history)
        
        # If the emotion predicted by the custom model is not in the database, methods_used will be empty.
        methods_names = [m['nom'] for m in methods_used]
        
        return jsonify({
            "transcription": analysis_result["transcription"],
            "emotion": analysis_result["emotion"],
            "confidence": analysis_result["confidence"],
            "responseText": response_text,
            "methodsUsed": methods_names
        })
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({"error": f"An internal server error occurred: {e}"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
