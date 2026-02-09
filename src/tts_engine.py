"""
TTS Engine Module

Provides text-to-speech capabilities using pyttsx3 and Coqui TTS.
"""

import pyttsx3
from pathlib import Path
from typing import Union, Optional


class TTSEngine:
    """
    Text-to-Speech engine wrapper.
    """
    
    def __init__(self, engine_type: str = "pyttsx3", voice_id: Optional[int] = None):
        """
        Initialize TTS engine.
        
        Args:
            engine_type: TTS engine to use ('pyttsx3' or 'coqui')
            voice_id: Voice index to use
        """
        self.engine_type = engine_type
        
        if engine_type == "pyttsx3":
            self.engine = pyttsx3.init()
            if voice_id is not None:
                voices = self.engine.getProperty('voices')
                if voice_id < len(voices):
                    self.engine.setProperty('voice', voices[voice_id].id)
        else:
            # Coqui TTS placeholder
            self.engine = None
    
    def speak(self, text: str) -> None:
        """
        Speak text directly.
        
        Args:
            text: Text to speak
        """
        if self.engine_type == "pyttsx3":
            self.engine.say(text)
            self.engine.runAndWait()
    
    def save_to_file(self, text: str, output_path: Union[str, Path]) -> None:
        """
        Save speech to audio file.
        
        Args:
            text: Text to convert
            output_path: Path to save audio file
        """
        if self.engine_type == "pyttsx3":
            self.engine.save_to_file(text, str(output_path))
            self.engine.runAndWait()
    
    def set_rate(self, rate: int) -> None:
        """
        Set speech rate.
        
        Args:
            rate: Words per minute
        """
        if self.engine_type == "pyttsx3":
            self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume: float) -> None:
        """
        Set speech volume.
        
        Args:
            volume: Volume level (0.0 to 1.0)
        """
        if self.engine_type == "pyttsx3":
            self.engine.setProperty('volume', volume)
    
    def get_voices(self) -> list:
        """
        Get available voices.
        
        Returns:
            List of available voices
        """
        if self.engine_type == "pyttsx3":
            return self.engine.getProperty('voices')
        return []
    
    def get_rate(self) -> int:
        """
        Get current speech rate.
        
        Returns:
            Current rate
        """
        if self.engine_type == "pyttsx3":
            return self.engine.getProperty('rate')
        return 0
    
    def get_volume(self) -> float:
        """
        Get current volume.
        
        Returns:
            Current volume
        """
        if self.engine_type == "pyttsx3":
            return self.engine.getProperty('volume')
        return 0.0
