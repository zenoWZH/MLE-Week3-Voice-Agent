"""
ASR Client Module

Provides speech recognition using OpenAI Whisper.
"""

import whisper
import numpy as np
from pathlib import Path
from typing import Union, Optional, Dict
import librosa


class ASRClient:
    """
    Automatic Speech Recognition client using Whisper.
    """
    
    def __init__(self, model_name: str = "base", device: str = "cpu"):
        """
        Initialize ASR client.
        
        Args:
            model_name: Whisper model size (tiny, base, small, medium, large)
            device: Device to run on (cpu, cuda)
        """
        self.model_name = model_name
        self.device = device
        self.model = whisper.load_model(model_name, device=device)
        
    def transcribe(self, audio_path: Union[str, Path], 
                   language: Optional[str] = None,
                   verbose: bool = False) -> Dict:
        """
        Transcribe audio file to text.
        
        Args:
            audio_path: Path to audio file
            language: Language code (e.g., 'en', 'es'). None for auto-detect
            verbose: Print progress
            
        Returns:
            Dictionary with transcription results
        """
        options = {"language": language} if language else {}
        
        result = self.model.transcribe(
            str(audio_path),
            verbose=verbose,
            **options
        )
        
        return result
    
    def transcribe_text_only(self, audio_path: Union[str, Path],
                             language: Optional[str] = None) -> str:
        """
        Transcribe and return only the text.
        
        Args:
            audio_path: Path to audio file
            language: Language code
            
        Returns:
            Transcribed text
        """
        result = self.transcribe(audio_path, language=language)
        return result["text"]
    
    def transcribe_with_timestamps(self, audio_path: Union[str, Path],
                                   language: Optional[str] = None) -> list:
        """
        Transcribe with word-level timestamps.
        
        Args:
            audio_path: Path to audio file
            language: Language code
            
        Returns:
            List of segments with timestamps
        """
        result = self.transcribe(audio_path, language=language)
        return result["segments"]
    
    def detect_language(self, audio_path: Union[str, Path]) -> str:
        """
        Detect the language of the audio.
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Detected language code
        """
        result = self.transcribe(audio_path)
        return result["language"]
    
    def preprocess_audio(self, audio_path: Union[str, Path],
                        target_sr: int = 16000) -> np.ndarray:
        """
        Preprocess audio for transcription.
        
        Args:
            audio_path: Path to audio file
            target_sr: Target sample rate
            
        Returns:
            Preprocessed audio array
        """
        # Load and resample
        audio, sr = librosa.load(audio_path, sr=target_sr)
        
        # Normalize
        audio = audio / np.max(np.abs(audio))
        
        return audio
    
    def transcribe_array(self, audio_array: np.ndarray,
                        language: Optional[str] = None) -> str:
        """
        Transcribe audio from numpy array.
        
        Args:
            audio_array: Audio data as numpy array
            language: Language code
            
        Returns:
            Transcribed text
        """
        options = {"language": language} if language else {}
        result = self.model.transcribe(audio_array, **options)
        return result["text"]
    
    @staticmethod
    def list_available_models() -> list:
        """
        List available Whisper models.
        
        Returns:
            List of model names
        """
        return whisper.available_models()
