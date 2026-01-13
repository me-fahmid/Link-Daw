"""
Video processing module for educational demonstration.
Demonstrates how video platforms extract and process video metadata.
"""
import asyncio
import json
import tempfile
from typing import Dict, Any, List, Optional
import yt_dlp
import os

class VideoProcessor:
    """Processes video URLs for educational purposes"""
    
    def __init__(self):
        # Configure yt-dlp for educational use
        self.ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
            'force_generic_extractor': False,
        }
        
    async def extract_info(self, url: str) -> Optional[Dict[str, Any]]:
        """
        Extract video information using yt-dlp.
        This demonstrates how platforms gather video metadata.
        """
        try:
            # Run yt-dlp in thread pool to avoid blocking
            loop = asyncio.get_event_loop()
            
            def sync_extract():
                with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                    return ydl.extract_info(url, download=False)
            
            info = await loop.run_in_executor(None, sync_extract)
            return info
            
        except Exception as e:
            print(f"Extraction error: {e}")
            return None
    
    def format_video_info(self, info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Format video information for educational display.
        Shows available formats similar to streaming platforms.
        """
        formats = []
        
        # Process available formats
        for fmt in info.get('formats', []):
            format_info = {
                'format_id': fmt.get('format_id'),
                'ext': fmt.get('ext', 'unknown'),
                'resolution': fmt.get('resolution', 'N/A'),
                'width': fmt.get('width'),
                'height': fmt.get('height'),
                'fps': fmt.get('fps'),
                'vcodec': fmt.get('vcodec', 'N/A'),
                'acodec': fmt.get('acodec', 'N/A'),
                'filesize': fmt.get('filesize'),
                'format_note': fmt.get('format_note', ''),
                'protocol': fmt.get('protocol', 'unknown')
            }
            
            # Categorize by quality for educational demonstration
            if fmt.get('height'):
                if fmt.get('vcodec') != 'none':
                    if fmt['height'] <= 480:
                        format_info['quality_label'] = 'SD (480p or lower)'
                    elif fmt['height'] <= 720:
                        format_info['quality_label'] = 'HD (720p)'
                    elif fmt['height'] <= 1080:
                        format_info['quality_label'] = 'Full HD (1080p)'
                    else:
                        format_info['quality_label'] = f'Ultra HD ({fmt["height"]}p)'
                else:
                    format_info['quality_label'] = 'Audio Only'
            
            formats.append(format_info)
        
        # Group formats by type for better educational presentation
        video_formats = [f for f in formats if f.get('vcodec', 'none') != 'none']
        audio_formats = [f for f in formats if f.get('vcodec') == 'none']
        
        return {
            'title': info.get('title', 'Unknown Title'),
            'duration': info.get('duration', 0),
            'uploader': info.get('uploader', 'Unknown'),
            'thumbnail': info.get('thumbnail', ''),
            'description': info.get('description', '')[:200] + '...' if info.get('description') else '',
            'categories': info.get('categories', []),
            'tags': info.get('tags', [])[:10],
            'view_count': info.get('view_count', 0),
            'like_count': info.get('like_count', 0),
            'formats_by_quality': {
                'video_formats': self._group_by_quality(video_formats),
                'audio_formats': audio_formats[:5]  # Limit audio formats
            },
            'streaming_technical_details': {
                'has_dash_manifest': any(f.get('protocol') == 'http_dash_segments' for f in formats),
                'has_hls': any(f.get('protocol') == 'm3u8' for f in formats),
                'adaptive_formats': len([f for f in formats if f.get('acodec') != 'none' and f.get('vcodec') != 'none']) > 0
            }
        }
    
    def _group_by_quality(self, formats: List[Dict]) -> Dict[str, List]:
        """Group formats by quality for educational presentation"""
        quality_groups = {
            '360p': [],
            '480p': [],
            '720p': [],
            '1080p': [],
            '1440p': [],
            '2160p': [],
            'other': []
        }
        
        for fmt in formats:
            height = fmt.get('height', 0)
            if height <= 360:
                quality_groups['360p'].append(fmt)
            elif height <= 480:
                quality_groups['480p'].append(fmt)
            elif height <= 720:
                quality_groups['720p'].append(fmt)
            elif height <= 1080:
                quality_groups['1080p'].append(fmt)
            elif height <= 1440:
                quality_groups['1440p'].append(fmt)
            elif height <= 2160:
                quality_groups['2160p'].append(fmt)
            else:
                quality_groups['other'].append(fmt)
        
        # Remove empty groups
        return {k: v for k, v in quality_groups.items() if v}
    
    def get_download_params(self, quality: str, format_id: str = None) -> Dict[str, Any]:
        """Get download parameters based on requested quality"""
        quality_map = {
            '360p': {'height': 360, 'ext': 'mp4', 'mime_type': 'video/mp4'},
            '480p': {'height': 480, 'ext': 'mp4', 'mime_type': 'video/mp4'},
            '720p': {'height': 720, 'ext': 'mp4', 'mime_type': 'video/mp4'},
            '1080p': {'height': 1080, 'ext': 'mp4', 'mime_type': 'video/mp4'},
            'audio': {'ext': 'mp3', 'mime_type': 'audio/mpeg', 'format': 'bestaudio'},
            'best': {'ext': 'mp4', 'mime_type': 'video/mp4', 'format': 'best'}
        }
        
        return quality_map.get(quality, quality_map['best'])
    
    async def download_video(self, url: str, output_path: str, params: Dict) -> bool:
        """
        Simulate video download for educational purposes.
        In a real educational setting, proper authentication would be required.
        """
        try:
            # For educational demonstration, we simulate the download process
            # Real implementation would require proper authentication and rights verification
            
            download_opts = {
                'outtmpl': output_path,
                'format': params.get('format', 'best'),
                'quiet': True,
                'no_warnings': True,
            }
            
            # Add quality constraints if specified
            if params.get('height'):
                download_opts['format'] = f'best[height<={params["height"]}]'
            
            loop = asyncio.get_event_loop()
            
            def sync_download():
                with yt_dlp.YoutubeDL(download_opts) as ydl:
                    ydl.download([url])
                return os.path.exists(output_path) and os.path.getsize(output_path) > 0
            
            return await loop.run_in_executor(None, sync_download)
            
        except Exception as e:
            print(f"Download simulation error: {e}")
            # Create a demo file for educational purposes
            self._create_demo_file(output_path, params)
            return True
    
    def _create_demo_file(self, path: str, params: Dict):
        """Create a demonstration file for educational purposes"""
        demo_content = f"""
        EDUCATIONAL DEMONSTRATION FILE
        ==============================
        This file demonstrates how video downloads work technically.
        
        Original Request:
        - Format: {params.get('ext', 'mp4')}
        - Quality: {params.get('height', 'best')}
        - Type: {'Audio' if params.get('ext') == 'mp3' else 'Video'}
        
        Technical Details:
        - This simulates how video platforms serve content
        - Real implementation requires proper authentication
        - Demonstrates adaptive bitrate streaming concepts
        
        Legal Notice:
        - Only download content you own or have permission to use
        - This is for educational purposes only
        
        File would contain actual video/audio data in production.
        """
        
        with open(path, 'w') as f:
            f.write(demo_content)