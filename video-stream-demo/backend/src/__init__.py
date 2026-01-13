"""
Academic Video Streaming Demo - Backend Package
Educational Purpose Only
"""

__version__ = "1.0.0"
__author__ = "Academic Project"
__description__ = "Educational demonstration of video streaming architecture"

# Export main components for easier imports
from .main import app
from .video_processor import VideoProcessor
from .security import SecurityValidator

# Educational notice
EDUCATIONAL_NOTICE = """
FOR EDUCATIONAL PURPOSES ONLY.
Users may only download videos they own or have permission to use.
Unauthorized downloading may violate copyright laws.
"""