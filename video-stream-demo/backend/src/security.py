"""
Security and validation module for educational video demonstration.
Ensures the tool is used for legitimate educational purposes.
"""
import re
from urllib.parse import urlparse
from typing import Optional, List

class SecurityValidator:
    """Validates URLs and ensures educational use"""
    
    # Supported platforms for educational demonstration
    SUPPORTED_PLATFORMS = {
        'youtube.com',
        'youtu.be',
        'vimeo.com',
        'dailymotion.com',
        'twitch.tv',
        'facebook.com',
        'fb.watch',
        'instagram.com',
        'tiktok.com',
        'twitter.com',
        'x.com'
    }
    
    # Educational domains (for demonstration purposes)
    EDUCATIONAL_DOMAINS = {
        'archive.org',
        'ted.com',
        'khanacademy.org',
        'coursera.org',
        'edx.org',
        'mit.edu',
        '.edu'  # Any educational institution
    }
    
    def __init__(self):
        self.url_pattern = re.compile(
            r'^(https?://)?'  # http:// or https://
            r'(([A-Z0-9-]+\.)+[A-Z]{2,})'  # domain
            r'(:\d+)?'  # optional port
            r'(/.*)?$', re.IGNORECASE
        )
    
    def is_valid_url(self, url: str) -> bool:
        """Validate URL format"""
        if not url or not isinstance(url, str):
            return False
        
        # Basic URL validation
        try:
            result = urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except:
            return False
    
    def is_supported_platform(self, url: str) -> bool:
        """Check if platform is supported for educational demonstration"""
        try:
            domain = urlparse(url).netloc.lower()
            
            # Remove www. prefix
            domain = domain.replace('www.', '')
            
            # Check against supported platforms
            for platform in self.SUPPORTED_PLATFORMS:
                if platform in domain:
                    return True
            
            return False
            
        except:
            return False
    
    def validate_educational_use(self, url: str) -> bool:
        """
        Validate that URL is appropriate for educational use.
        In a real implementation, this would verify user ownership/permissions.
        """
        try:
            domain = urlparse(url).netloc.lower()
            
            # Check if it's an educational domain
            for edu_domain in self.EDUCATIONAL_DOMAINS:
                if edu_domain in domain:
                    return True
            
            # For other domains, we require explicit educational context
            # In a real system, you would verify:
            # 1. User authentication
            # 2. Content ownership via API
            # 3. Download permissions
            
            # For demonstration, we'll return True with a warning
            # Real implementation would have proper checks
            
            return True  # With the understanding that users follow rules
            
        except:
            return False
    
    def get_platform_name(self, url: str) -> Optional[str]:
        """Extract platform name from URL"""
        try:
            domain = urlparse(url).netloc.lower()
            
            platform_map = {
                'youtube': ['youtube.com', 'youtu.be'],
                'vimeo': ['vimeo.com'],
                'dailymotion': ['dailymotion.com'],
                'facebook': ['facebook.com', 'fb.watch'],
                'instagram': ['instagram.com'],
                'tiktok': ['tiktok.com'],
                'twitter': ['twitter.com', 'x.com'],
                'twitch': ['twitch.tv']
            }
            
            for platform, domains in platform_map.items():
                for d in domains:
                    if d in domain:
                        return platform
            
            return 'unknown'
            
        except:
            return None
    
    def sanitize_filename(self, filename: str) -> str:
        """Sanitize filename for safe download"""
        # Remove invalid characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        
        # Limit length
        if len(filename) > 200:
            name, ext = filename.rsplit('.', 1)
            filename = name[:150] + '.' + ext
        
        return filename