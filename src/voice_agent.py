"""
Voice Agent Module

Complete voice agent integrating ASR, LLM, TTS, and conversation management.
"""

from pathlib import Path
from typing import Union, Optional, Dict
import asyncio
from concurrent.futures import ThreadPoolExecutor

from .asr_client import ASRClient
from .tts_engine import TTSEngine
from .conversation_manager import ConversationManager


class VoiceAgent:
    """
    Complete voice agent with ASR, TTS, and conversation capabilities.
    """
    
    def __init__(self, 
                 whisper_model: str = "base",
                 max_history: int = 5,
                 tts_engine: str = "pyttsx3",
                 llm_client: Optional[object] = None):
        """
        Initialize voice agent.
        
        Args:
            whisper_model: Whisper model size
            max_history: Maximum conversation history
            tts_engine: TTS engine type
            llm_client: Optional LLM client for responses
        """
        self.asr = ASRClient(model_name=whisper_model)
        self.tts = TTSEngine(engine_type=tts_engine)
        self.conversation = ConversationManager(max_turns=max_history)
        self.llm_client = llm_client
        self.session_id = self.conversation.create_session()
    
    def transcribe(self, audio_path: Union[str, Path], 
                   language: Optional[str] = None) -> str:
        """
        Transcribe audio to text.
        
        Args:
            audio_path: Path to audio file
            language: Language code
            
        Returns:
            Transcribed text
        """
        return self.asr.transcribe_text_only(audio_path, language=language)
    
    def speak(self, text: str, save_path: Optional[Union[str, Path]] = None) -> None:
        """
        Convert text to speech.
        
        Args:
            text: Text to speak
            save_path: Optional path to save audio
        """
        if save_path:
            self.tts.save_to_file(text, save_path)
        else:
            self.tts.speak(text)
    
    def generate_response(self, user_text: str) -> str:
        """
        Generate response to user input.
        
        Args:
            user_text: User's input text
            
        Returns:
            Assistant's response
        """
        if self.llm_client:
            # Get conversation history for context
            history = self.conversation.format_history(self.session_id, format_type="llm")
            
            # Build prompt with context
            prompt = f"{history}\nUser: {user_text}\nAssistant:"
            
            # Generate response
            response = self.llm_client.generate(prompt)
        else:
            # Simple fallback response
            response = f"I heard you say: {user_text}"
        
        # Add to conversation history
        self.conversation.add_turn(self.session_id, user_text, response)
        
        return response
    
    def process_voice_input(self, 
                           audio_path: Union[str, Path],
                           response_path: Optional[Union[str, Path]] = None,
                           language: Optional[str] = None) -> Dict:
        """
        Complete voice pipeline: audio in → audio out.
        
        Args:
            audio_path: Path to input audio
            response_path: Optional path to save response audio
            language: Language code for ASR
            
        Returns:
            Dictionary with processing results
        """
        # ASR
        user_text = self.transcribe(audio_path, language=language)
        
        # Generate response
        response_text = self.generate_response(user_text)
        
        # TTS
        self.speak(response_text, save_path=response_path)
        
        return {
            'user_text': user_text,
            'response_text': response_text,
            'response_audio': str(response_path) if response_path else None
        }
    
    async def async_process_voice_input(self,
                                       audio_path: Union[str, Path],
                                       response_path: Optional[Union[str, Path]] = None,
                                       language: Optional[str] = None) -> Dict:
        """
        Async version of voice processing.
        
        Args:
            audio_path: Path to input audio
            response_path: Optional path to save response audio
            language: Language code
            
        Returns:
            Dictionary with processing results
        """
        loop = asyncio.get_event_loop()
        
        with ThreadPoolExecutor() as executor:
            # Run blocking operations in executor
            user_text = await loop.run_in_executor(
                executor,
                self.transcribe,
                audio_path,
                language
            )
            
            response_text = await loop.run_in_executor(
                executor,
                self.generate_response,
                user_text
            )
            
            await loop.run_in_executor(
                executor,
                self.speak,
                response_text,
                response_path
            )
        
        return {
            'user_text': user_text,
            'response_text': response_text,
            'response_audio': str(response_path) if response_path else None
        }
    
    def get_history(self) -> list:
        """
        Get conversation history.
        
        Returns:
            List of conversation turns
        """
        return self.conversation.get_history(self.session_id)
    
    def clear_history(self) -> None:
        """Clear conversation history."""
        self.conversation.clear_history(self.session_id)
    
    def save_conversation(self, filepath: Path) -> None:
        """
        Save conversation to file.
        
        Args:
            filepath: Path to save file
        """
        self.conversation.save_session(self.session_id, filepath)
    
    def set_tts_rate(self, rate: int) -> None:
        """
        Set TTS speech rate.
        
        Args:
            rate: Words per minute
        """
        self.tts.set_rate(rate)
    
    def set_tts_volume(self, volume: float) -> None:
        """
        Set TTS volume.
        
        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self.tts.set_volume(volume)
