"""
Text-to-Speech Service

Converts text to natural-sounding audio.
Uses gTTS (free) by default, with option to upgrade to Google Cloud TTS.
"""

import os
import hashlib
from pathlib import Path
from typing import Optional
from gtts import gTTS


class TTSService:
    def __init__(self, output_dir: str = "backend/media/audio"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def _get_cache_path(self, text: str, language: str) -> Path:
        """Generate cache file path based on text hash"""
        text_hash = hashlib.md5(f"{text}_{language}".encode()).hexdigest()
        return self.output_dir / f"{text_hash}.mp3"
    
    def generate_audio(self, text: str, language: str = "en") -> str:
        """
        Generate audio from text using gTTS.
        
        Args:
            text: Text to convert to speech
            language: Language code (en, hi, etc.)
            
        Returns:
            Relative path to audio file
        """
        # Check cache first
        cache_path = self._get_cache_path(text, language)
        
        if cache_path.exists():
            print(f"[TTS] Using cached audio: {cache_path.name}")
            return str(cache_path.relative_to("backend"))
        
        try:
            # Generate audio with gTTS
            print(f"[TTS] Generating audio for {len(text)} characters...")
            
            # Map language codes
            lang_map = {
                "en": "en",
                "hi": "hi",
                "mr": "mr",  # Marathi
                "en-IN": "en"
            }
            gtts_lang = lang_map.get(language, "en")
            
            tts = gTTS(text=text, lang=gtts_lang, slow=False)
            tts.save(str(cache_path))
            
            print(f"[TTS] Audio generated: {cache_path.name}")
            return str(cache_path.relative_to("backend"))
            
        except Exception as e:
            print(f"[TTS] Error generating audio: {e}")
            return ""
    
    def generate_audio_google_cloud(self, text: str, language: str = "en-IN") -> str:
        """
        Generate audio using Google Cloud TTS (premium quality).
        Requires GOOGLE_APPLICATION_CREDENTIALS environment variable.
        
        Args:
            text: Text to convert to speech
            language: Language code with region (en-IN, hi-IN, etc.)
            
        Returns:
            Relative path to audio file
        """
        try:
            from google.cloud import texttospeech
            
            # Check cache first
            cache_path = self._get_cache_path(text, language)
            if cache_path.exists():
                return str(cache_path.relative_to("backend"))
            
            # Initialize client
            client = texttospeech.TextToSpeechClient()
            
            # Set up synthesis input
            synthesis_input = texttospeech.SynthesisInput(text=text)
            
            # Voice configuration
            voice_config = {
                "en-IN": ("en-IN-Wavenet-D", texttospeech.SsmlVoiceGender.MALE),
                "hi-IN": ("hi-IN-Wavenet-D", texttospeech.SsmlVoiceGender.MALE),
                "mr-IN": ("mr-IN-Wavenet-A", texttospeech.SsmlVoiceGender.FEMALE),
            }
            
            voice_name, gender = voice_config.get(
                language, 
                ("en-IN-Wavenet-D", texttospeech.SsmlVoiceGender.MALE)
            )
            
            voice = texttospeech.VoiceSelectionParams(
                language_code=language,
                name=voice_name,
                ssml_gender=gender
            )
            
            # Audio configuration
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3,
                speaking_rate=1.0,
                pitch=0.0
            )
            
            # Generate audio
            response = client.synthesize_speech(
                input=synthesis_input,
                voice=voice,
                audio_config=audio_config
            )
            
            # Save audio
            with open(cache_path, "wb") as out:
                out.write(response.audio_content)
            
            print(f"[TTS] Google Cloud audio generated: {cache_path.name}")
            return str(cache_path.relative_to("backend"))
            
        except ImportError:
            print("[TTS] Google Cloud TTS not available, falling back to gTTS")
            return self.generate_audio(text, language.split("-")[0])
        except Exception as e:
            print(f"[TTS] Google Cloud TTS error: {e}, falling back to gTTS")
            return self.generate_audio(text, language.split("-")[0])
    
    def cleanup_old_files(self, days: int = 7):
        """Remove audio files older than specified days"""
        import time
        current_time = time.time()
        
        for audio_file in self.output_dir.glob("*.mp3"):
            file_age_days = (current_time - audio_file.stat().st_mtime) / 86400
            if file_age_days > days:
                audio_file.unlink()
                print(f"[TTS] Cleaned up old file: {audio_file.name}")
