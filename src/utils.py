"""
Utility Functions Module

Common utility functions for voice agent operations.
"""

from pathlib import Path
from typing import Union, Tuple
import numpy as np
import soundfile as sf
import librosa


def save_audio(audio_data: np.ndarray, 
               output_path: Union[str, Path],
               sample_rate: int = 16000) -> None:
    """
    Save audio data to file.
    
    Args:
        audio_data: Audio as numpy array
        output_path: Path to save file
        sample_rate: Sample rate in Hz
    """
    sf.write(str(output_path), audio_data, sample_rate)


def load_audio(audio_path: Union[str, Path],
               target_sr: int = 16000) -> Tuple[np.ndarray, int]:
    """
    Load audio file.
    
    Args:
        audio_path: Path to audio file
        target_sr: Target sample rate
        
    Returns:
        Tuple of (audio_data, sample_rate)
    """
    audio, sr = librosa.load(str(audio_path), sr=target_sr)
    return audio, sr


def normalize_audio(audio_data: np.ndarray) -> np.ndarray:
    """
    Normalize audio to [-1, 1] range.
    
    Args:
        audio_data: Audio as numpy array
        
    Returns:
        Normalized audio
    """
    max_val = np.max(np.abs(audio_data))
    if max_val > 0:
        return audio_data / max_val
    return audio_data


def trim_silence(audio_data: np.ndarray,
                 threshold: float = 0.01,
                 sample_rate: int = 16000) -> np.ndarray:
    """
    Trim silence from beginning and end of audio.
    
    Args:
        audio_data: Audio as numpy array
        threshold: Amplitude threshold for silence
        sample_rate: Sample rate in Hz
        
    Returns:
        Trimmed audio
    """
    trimmed, _ = librosa.effects.trim(audio_data, top_db=20)
    return trimmed


def get_audio_duration(audio_path: Union[str, Path]) -> float:
    """
    Get duration of audio file in seconds.
    
    Args:
        audio_path: Path to audio file
        
    Returns:
        Duration in seconds
    """
    audio, sr = load_audio(audio_path)
    return len(audio) / sr


def format_duration(seconds: float) -> str:
    """
    Format duration in human-readable format.
    
    Args:
        seconds: Duration in seconds
        
    Returns:
        Formatted string (e.g., "1m 30s")
    """
    if seconds < 60:
        return f"{seconds:.1f}s"
    
    minutes = int(seconds // 60)
    remaining_seconds = seconds % 60
    
    if minutes < 60:
        return f"{minutes}m {remaining_seconds:.0f}s"
    
    hours = int(minutes // 60)
    remaining_minutes = minutes % 60
    
    return f"{hours}h {remaining_minutes}m"


def validate_audio_file(audio_path: Union[str, Path]) -> bool:
    """
    Validate if file is a valid audio file.
    
    Args:
        audio_path: Path to audio file
        
    Returns:
        True if valid, False otherwise
    """
    try:
        audio, sr = load_audio(audio_path)
        return len(audio) > 0 and sr > 0
    except Exception:
        return False


def resample_audio(audio_data: np.ndarray,
                  orig_sr: int,
                  target_sr: int) -> np.ndarray:
    """
    Resample audio to different sample rate.
    
    Args:
        audio_data: Audio as numpy array
        orig_sr: Original sample rate
        target_sr: Target sample rate
        
    Returns:
        Resampled audio
    """
    return librosa.resample(audio_data, orig_sr=orig_sr, target_sr=target_sr)


def merge_audio_files(audio_paths: list,
                     output_path: Union[str, Path],
                     sample_rate: int = 16000) -> None:
    """
    Merge multiple audio files into one.
    
    Args:
        audio_paths: List of audio file paths
        output_path: Path to save merged file
        sample_rate: Sample rate for output
    """
    merged_audio = []
    
    for path in audio_paths:
        audio, sr = load_audio(path, target_sr=sample_rate)
        merged_audio.append(audio)
    
    combined = np.concatenate(merged_audio)
    save_audio(combined, output_path, sample_rate)


def split_audio(audio_path: Union[str, Path],
               segment_duration: float = 30.0,
               output_dir: Union[str, Path] = "segments") -> list:
    """
    Split audio into segments.
    
    Args:
        audio_path: Path to audio file
        segment_duration: Duration of each segment in seconds
        output_dir: Directory to save segments
        
    Returns:
        List of segment file paths
    """
    audio, sr = load_audio(audio_path)
    segment_samples = int(segment_duration * sr)
    
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    segment_paths = []
    
    for i in range(0, len(audio), segment_samples):
        segment = audio[i:i + segment_samples]
        if len(segment) > 0:
            segment_file = output_path / f"segment_{i//segment_samples:03d}.wav"
            save_audio(segment, segment_file, sr)
            segment_paths.append(segment_file)
    
    return segment_paths


def calculate_snr(audio_data: np.ndarray) -> float:
    """
    Calculate Signal-to-Noise Ratio.
    
    Args:
        audio_data: Audio as numpy array
        
    Returns:
        SNR in dB
    """
    # Simple SNR estimation
    signal_power = np.mean(audio_data ** 2)
    noise_estimate = np.percentile(np.abs(audio_data), 10) ** 2
    
    if noise_estimate > 0:
        snr = 10 * np.log10(signal_power / noise_estimate)
        return snr
    return float('inf')
