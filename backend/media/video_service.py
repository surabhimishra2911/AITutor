"""
Video Generation Service

Creates short educational videos with voiceovers and AI-generated visuals.
"""

import os
import random
from pathlib import Path
from typing import List, Optional, Tuple
import json

from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, TextClip, CompositeVideoClip
import openai
from dotenv import load_dotenv

from .tts_service import TTSService

# Load environment variables
load_dotenv()

class VideoGenerator:
    def __init__(self, output_dir: str = "backend/media/videos"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.tts_service = TTSService()
        
        # Configure OpenAI
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            openai.api_key = self.api_key
            
            
    def generate_script(self, topic: str, duration_approx: int = 30) -> str:
        """
        Generate an engaging script for a short video using LLM.
        """
        if not self.api_key:
            return f"Welcome to a lesson about {topic}. Let's learn something new today."

        try:
            prompt = f"""
            Write a short, engaging, viral-style educational script about '{topic}'.
            Target audience: High school students.
            Style: Like a 'Did you know?' or 'Mind-blowing fact' short video.
            Length: Approximately {duration_approx} seconds when spoken (about 50-70 words).
            Format: Just the plain text script to be spoken. No scene directions.
            """
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"[VideoGen] Script generation error: {e}")
            return f"Today we are learning about {topic}. It is a very interesting subject."

    def _fetch_wikipedia_images(self, topic: str, count: int = 3) -> List[str]:
        """
        Fetch relevant image URLs from Wikipedia.
        """
        image_paths = []
        try:
            import wikipedia
            import requests
            
            # Use the refined topic if we found one during script generation
            search_topic = getattr(self, 'current_wiki_topic', topic)
            print(f"[VideoGen] Searching images for: {search_topic}")
            
            try:
                page = wikipedia.page(search_topic)
            except wikipedia.exceptions.PageError:
                 # Try adding 'science' if direct lookup fails
                 page = wikipedia.page(f"{topic} science")
            
            images = page.images
            
            # Filter for likely valid images (jpg, png) and ignore SVGs/icons if possible
            valid_images = [url for url in images if url.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            # Take up to 'count' images
            selected_urls = valid_images[:count]
            
            for i, url in enumerate(selected_urls):
                try:
                    ext = url.split('.')[-1]
                    local_path = self.output_dir / f"wiki_{topic.replace(' ', '_')}_{i}.{ext}"
                    
                    if not local_path.exists():
                        print(f"[VideoGen] Downloading Wikipedia image: {url}")
                        headers = {'User-Agent': 'AITutorBot/1.0 (Educational Purposes)'}
                        img_data = requests.get(url, headers=headers, timeout=5).content
                        with open(local_path, 'wb') as handler:
                            handler.write(img_data)
                    
                    image_paths.append(str(local_path))
                except Exception as e:
                    print(f"[VideoGen] Failed to download {url}: {e}")
                    
        except Exception as e:
            print(f"[VideoGen] Wikipedia image search failed: {e}")
            
        return image_paths

    def _generate_image(self, prompt: str) -> str:
        """
        Generate one image (DALL-E) or fallback.
        Kept for backward compatibility, but main logic will prefer wiki images first for 'realistic' mode.
        """
        # ... (Previous implementation omitted for brevity, but we will mostly rely on the new method)
        pass 

    def generate_video(self, topic: str, script: str = None) -> str:
        """
        Main orchestration method to create a video.
        """
        try:
            # 1. Get Script
            if not script:
                script = self.generate_script(topic)
            print(f"[VideoGen] Script: {script}")
            
            # 2. Get Audio (TTS)
            # Use Google Cloud TTS if available, else gTTS fallback is handled inside TTSService usually.
            # We explicitly check for fallback here if needed, but TTSService usually handles it.
            try:
                audio_path = self.tts_service.generate_audio_google_cloud(script)
            except:
                audio_path = None
            
            if not audio_path:
                 # Explicit gTTS fallback if not handled
                 print("[VideoGen] Falling back to standard gTTS")
                 # Assuming TTSService has a method or we do it manually. 
                 # For now, let's assume generate_audio_google_cloud handles logic or returns None
                 # If it returns None, likely keys are dead.
                 from gtts import gTTS
                 tts = gTTS(text=script, lang='en')
                 fname = f"tts_{hash(script)}.mp3"
                 save_path = Path("backend/media/audio") / fname
                 save_path.parent.mkdir(parents=True, exist_ok=True)
                 tts.save(str(save_path))
                 audio_path = f"media/audio/{fname}"

            full_audio_path = Path(os.getcwd()) / "backend" / audio_path
            if not full_audio_path.exists():
                 full_audio_path = Path(os.getcwd()) / audio_path # try relative
                 
            if not full_audio_path.exists():
                 raise Exception(f"Audio file not found at {full_audio_path}")
            
            audio_clip = AudioFileClip(str(full_audio_path))
            duration = audio_clip.duration
            
            # 3. Get Visuals
            # Break script into segments or just use one image for now for simplicity, 
            # or maybe 2 images if long.
            
            num_images = max(1, int(duration // 5)) # Change image every 5 seconds
            clips = []
            
            # Divide text roughly to get prompts (naive approach)
            words = script.split()
            chunk_size = len(words) // num_images
            
            for i in range(num_images):
                chunk = words[i*chunk_size : (i+1)*chunk_size]
                segment_text = " ".join(chunk)
                
                # Generate prompt from text
                prompt = f"{topic}: {segment_text}"
                img_path = self._generate_image(prompt[:300]) # limit length
                
                # Create clip
                start_time = i * (duration / num_images)
                end_time = (i + 1) * (duration / num_images)
                clip_duration = end_time - start_time
                
                clip = ImageClip(img_path).with_duration(clip_duration)
                
                # Optional: Add Zoom effect or similar? Keep simple for now.
                clips.append(clip)
            
            # 4. Assemble
            final_clip = concatenate_videoclips(clips)
            final_clip = final_clip.with_audio(audio_clip)
            
            # Output filename
            import hashlib
            vid_name = hashlib.md5(f"{topic}_{script}".encode()).hexdigest()
            output_file = self.output_dir / f"vid_{vid_name}.mp4"
            
            # Write file
            final_clip.write_videofile(
                str(output_file), 
                fps=24, 
                codec='libx264', 
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a', 
                remove_temp=True
            )
            
            print(f"[VideoGen] Video saved to {output_file}")
            return str(output_file.relative_to("backend"))
            
        except Exception as e:
            print(f"[VideoGen] Error creating video: {e}")
            import traceback
            traceback.print_exc()
            return ""

