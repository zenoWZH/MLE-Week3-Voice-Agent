"""
Conversation Manager Module

Manages conversation history and session state for voice agents.
"""

from collections import deque
from datetime import datetime
from typing import Dict, List, Optional
import uuid
import json
from pathlib import Path


class ConversationManager:
    """
    Manages conversation sessions and history.
    """
    
    def __init__(self, max_turns: int = 5):
        """
        Initialize conversation manager.
        
        Args:
            max_turns: Maximum number of turns to keep in history
        """
        self.max_turns = max_turns
        self.sessions = {}
    
    def create_session(self) -> str:
        """
        Create a new conversation session.
        
        Returns:
            Session ID
        """
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            'history': deque(maxlen=self.max_turns),
            'created_at': datetime.now().isoformat(),
            'last_active': datetime.now().isoformat()
        }
        return session_id
    
    def add_turn(self, session_id: str, user_message: str, 
                 assistant_message: str) -> None:
        """
        Add a conversation turn to session history.
        
        Args:
            session_id: Session ID
            user_message: User's message
            assistant_message: Assistant's response
        """
        if session_id not in self.sessions:
            raise ValueError(f"Session {session_id} not found")
        
        self.sessions[session_id]['history'].append({
            'user': user_message,
            'assistant': assistant_message,
            'timestamp': datetime.now().isoformat()
        })
        
        self.sessions[session_id]['last_active'] = datetime.now().isoformat()
    
    def get_history(self, session_id: str) -> List[Dict]:
        """
        Get conversation history for a session.
        
        Args:
            session_id: Session ID
            
        Returns:
            List of conversation turns
        """
        if session_id not in self.sessions:
            return []
        return list(self.sessions[session_id]['history'])
    
    def format_history(self, session_id: str, format_type: str = "text") -> str:
        """
        Format conversation history for display or LLM context.
        
        Args:
            session_id: Session ID
            format_type: Format type ('text', 'json', 'llm')
            
        Returns:
            Formatted history string
        """
        history = self.get_history(session_id)
        
        if format_type == "json":
            return json.dumps(history, indent=2)
        
        elif format_type == "llm":
            # Format for LLM context
            lines = []
            for turn in history:
                lines.append(f"User: {turn['user']}")
                lines.append(f"Assistant: {turn['assistant']}")
            return "\n".join(lines)
        
        else:  # text
            lines = []
            for i, turn in enumerate(history, 1):
                lines.append(f"Turn {i}:")
                lines.append(f"  User: {turn['user']}")
                lines.append(f"  Assistant: {turn['assistant']}")
                lines.append("")
            return "\n".join(lines)
    
    def clear_history(self, session_id: str) -> None:
        """
        Clear conversation history for a session.
        
        Args:
            session_id: Session ID
        """
        if session_id in self.sessions:
            self.sessions[session_id]['history'].clear()
    
    def delete_session(self, session_id: str) -> None:
        """
        Delete a session completely.
        
        Args:
            session_id: Session ID
        """
        if session_id in self.sessions:
            del self.sessions[session_id]
    
    def save_session(self, session_id: str, filepath: Path) -> None:
        """
        Save session to file.
        
        Args:
            session_id: Session ID
            filepath: Path to save file
        """
        if session_id not in self.sessions:
            raise ValueError(f"Session {session_id} not found")
        
        session_data = {
            'session_id': session_id,
            'history': list(self.sessions[session_id]['history']),
            'created_at': self.sessions[session_id]['created_at'],
            'last_active': self.sessions[session_id]['last_active']
        }
        
        with open(filepath, 'w') as f:
            json.dump(session_data, f, indent=2)
    
    def load_session(self, filepath: Path) -> str:
        """
        Load session from file.
        
        Args:
            filepath: Path to session file
            
        Returns:
            Session ID
        """
        with open(filepath, 'r') as f:
            session_data = json.load(f)
        
        session_id = session_data['session_id']
        self.sessions[session_id] = {
            'history': deque(session_data['history'], maxlen=self.max_turns),
            'created_at': session_data['created_at'],
            'last_active': session_data['last_active']
        }
        
        return session_id
    
    def get_session_count(self) -> int:
        """
        Get number of active sessions.
        
        Returns:
            Number of sessions
        """
        return len(self.sessions)
    
    def list_sessions(self) -> List[Dict]:
        """
        List all active sessions with metadata.
        
        Returns:
            List of session info dictionaries
        """
        sessions_info = []
        for session_id, session_data in self.sessions.items():
            sessions_info.append({
                'session_id': session_id,
                'turn_count': len(session_data['history']),
                'created_at': session_data['created_at'],
                'last_active': session_data['last_active']
            })
        return sessions_info
