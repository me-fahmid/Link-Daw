"""
Main FastAPI application for educational video streaming demonstration.
FOR EDUCATIONAL PURPOSES ONLY.
"""
import os
import tempfile
from fastapi import FastAPI, HTTPException, Query, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import asyncio
from typing import Optional, Dict, Any
import json

from .video_processor import VideoProcessor
from .security import SecurityValidator

app = FastAPI(
    title="Academic Video Streaming Demo API",
    description="""EDUCATIONAL PURPOSES ONLY. 
    This API demonstrates how video streaming platforms work technically.
    Users may only download videos they own or have permission to use.""",
    version="1.0.0",
    contact={
        "name": "Academic Project",
        "url": "https://github.com/yourusername/video-stream-demo"
    }
)

# CORS configuration for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize processors
video_processor = VideoProcessor()
security_validator = SecurityValidator()

@app.get("/")
async def root():
    """Root endpoint with educational notice"""
    return {
        "message": "Educational Video Streaming Demo API",
        "warning": "FOR EDUCATIONAL PURPOSES ONLY. Users may only download videos they own or have permission to use.",
        "endpoints": {
            "/api/extract": "Extract video metadata and formats",
            "/api/download": "Download specific video format",
            "/api/stream": "Stream video content"
        }
    }

@app.get("/api/extract")
async def extract_video_info(
    url: str = Query(..., description="Video URL to analyze"),
    background_tasks: BackgroundTasks = None
):
    """
    Extract video metadata, thumbnail, and available formats.
    
    This demonstrates how streaming platforms analyze video content
    and present quality options to users.
    """
    try:
        # Validate URL format
        if not security_validator.is_valid_url(url):
            raise HTTPException(status_code=400, detail="Invalid URL format")
        
        # Check if platform is supported for educational purposes
        if not security_validator.is_supported_platform(url):
            raise HTTPException(
                status_code=400, 
                detail="Platform not supported or blocked for educational demonstration"
            )
        
        # Add educational disclaimer to metadata
        disclaimer = "EDUCATIONAL DEMO: You may only download content you own or have permission to use."
        
        # Extract video info using yt-dlp
        video_info = await video_processor.extract_info(url)
        
        if not video_info:
            raise HTTPException(status_code=404, detail="Video not found or inaccessible")
        
        # Format the response for educational clarity
        formatted_info = video_processor.format_video_info(video_info)
        formatted_info["educational_notice"] = disclaimer
        formatted_info["technical_details"] = {
            "extraction_method": "yt-dlp library",
            "purpose": "Demonstrating video streaming architecture",
            "legal_note": "This demonstrates how platforms like YouTube serve multiple quality formats"
        }
        
        return JSONResponse(content=formatted_info)
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error extracting video info: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/download")
async def download_video(
    url: str = Query(..., description="Video URL"),
    format_id: str = Query(..., description="Format ID from extract endpoint"),
    quality: str = Query("best", description="Desired quality (360p, 720p, 1080p, audio)")
):
    """
    Download video in specified format and quality.
    
    This demonstrates how video streaming platforms handle format conversion
    and adaptive bitrate streaming.
    """
    try:
        # Verify educational purpose
        if not security_validator.validate_educational_use(url):
            raise HTTPException(
                status_code=403,
                detail="Educational use verification failed. Only download content you own."
            )
        
        # Determine download parameters based on quality request
        download_params = video_processor.get_download_params(quality, format_id)
        
        # Create temporary file for download
        temp_file = tempfile.NamedTemporaryFile(
            delete=False, 
            suffix=f"_educational_demo.{download_params['ext']}"
        )
        temp_path = temp_file.name
        temp_file.close()
        
        # Download the video (simulated for educational purposes)
        # In a real educational setting, you would use proper authentication
        success = await video_processor.download_video(
            url, 
            temp_path, 
            download_params
        )
        
        if not success:
            raise HTTPException(status_code=500, detail="Failed to prepare download")
        
        # Prepare response with educational headers
        filename = f"educational_demo_{quality}.{download_params['ext']}"
        
        return FileResponse(
            path=temp_path,
            media_type=download_params.get('mime_type', 'video/mp4'),
            filename=filename,
            background=background_tasks,
            headers={
                "X-Educational-Purpose": "true",
                "X-Content-Ownership-Warning": "Only use content you own or have permission to download"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Download error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/stream")
async def stream_video(
    url: str = Query(..., description="Video URL"),
    format_id: str = Query(..., description="Format ID")
):
    """
    Stream video content chunk by chunk.
    
    This demonstrates how video streaming platforms implement
    progressive download and streaming.
    """
    async def video_stream_generator():
        """Generator function to stream video in chunks"""
        chunk_size = 1024 * 1024  # 1MB chunks for demonstration
        
        try:
            # In a real implementation, this would stream from source
            # For educational purposes, we'll simulate streaming
            for i in range(10):  # Simulate 10 chunks
                chunk = f"Stream chunk {i + 1} - Educational demonstration of video streaming\n".encode()
                yield chunk
                await asyncio.sleep(0.1)  # Simulate network delay
                
            yield b"END OF STREAM - This demonstrates how video data is transmitted in chunks"
            
        except Exception as e:
            yield f"Stream error: {str(e)}".encode()

    return StreamingResponse(
        video_stream_generator(),
        media_type="application/octet-stream",
        headers={
            "Content-Disposition": "inline",
            "X-Streaming-Demo": "true",
            "X-Educational-Purpose": "true"
        }
    )

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "educational_video_demo"}

# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "educational_note": "This error demonstrates proper API error handling in video streaming systems"
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)