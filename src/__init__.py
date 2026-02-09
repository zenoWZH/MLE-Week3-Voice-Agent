"""
Week 3: Voice Agent Development

This package provides voice processing utilities for the research agent.
"""

from .asr_client import ASRClient
from .tts_engine import TTSEngine
from .conversation_manager import ConversationManager
from .voice_agent import VoiceAgent
from .utils import save_audio, load_audio, format_duration

__version__ = "1.0.0"
__all__ = [
    'ASRClient',
    'TTSEngine',
    'ConversationManager',
    'VoiceAgent',
    'save_audio',
    'load_audio',
    'format_duration'
]
