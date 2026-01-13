/**
 * Educational Video Streaming Demo - Frontend JavaScript
 * FOR EDUCATIONAL PURPOSES ONLY
 */

// API Configuration
const API_BASE_URL = 'http://localhost:8000';
let currentVideoData = null;
let selectedQuality = '360p';

// DOM Elements
const videoUrlInput = document.getElementById('videoUrl');
const fetchBtn = document.getElementById('fetchBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const videoInfo = document.getElementById('videoInfo');
const errorDisplay = document.getElementById('errorDisplay');
const errorMessage = document.getElementById('errorMessage');

// Educational Notice Display
function showEducationalNotice() {
    const notice = `
        <div class="educational-alert">
            <strong>Educational Purpose:</strong> 
            This tool demonstrates video streaming technology. 
            Only download content you own or have permission to use.
        </div>
    `;
    alert(notice); // In production, use a modal
}

// Format duration from seconds to HH:MM:SS
function formatDuration(seconds) {
    if (!seconds) return '00:00';
    
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = Math.floor(seconds % 60);
    
    if (hours > 0) {
        return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }
    return `${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
}

// Format file size
function formatFileSize(bytes) {
    if (!bytes || bytes === 0) return 'Unknown size';
    
    const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
    const i = Math.floor(Math.log(bytes) / Math.log(1024));
    return Math.round(bytes / Math.pow(1024, i), 2) + ' ' + sizes[i];
}

// Show loading state
function showLoading() {
    loadingIndicator.classList.remove('hidden');
    videoInfo.classList.add('hidden');
    errorDisplay.classList.add('hidden');
    fetchBtn.disabled = true;
    fetchBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Analyzing...';
}

// Hide loading state
function hideLoading() {
    loadingIndicator.classList.add('hidden');
    fetchBtn.disabled = false;
    fetchBtn.innerHTML = '<i class="fas fa-search"></i> Analyze Video';
}

// Show error message
function showError(message) {
    errorDisplay.classList.remove('hidden');
    errorMessage.textContent = message;
    hideLoading();
}

// Show video information
function showVideoInfo(data) {
    videoInfo.classList.remove('hidden');
    errorDisplay.classList.add('hidden');
    
    // Update basic metadata
    document.getElementById('videoTitle').textContent = data.title || 'Unknown Title';
    document.getElementById('videoUploader').textContent = data.uploader || 'Unknown Uploader';
    document.getElementById('videoViews').textContent = 
        data.view_count ? `${data.view_count.toLocaleString()} views` : '0 views';
    document.getElementById('videoDurationText').textContent = formatDuration(data.duration);
    document.getElementById('videoCategory').textContent = 
        data.categories && data.categories.length > 0 ? data.categories[0] : 'Uncategorized';
    document.getElementById('videoDescription').textContent = 
        data.description || 'No description available.';
    
    // Update thumbnail
    const thumbnailImg = document.getElementById('videoThumbnail');
    if (data.thumbnail) {
        thumbnailImg.src = data.thumbnail;
        thumbnailImg.alt = `Thumbnail for ${data.title}`;
    }
    
    // Update duration badge
    document.getElementById('videoDuration').textContent = formatDuration(data.duration);
    
    // Render formats
    renderFormats(data.formats_by_quality);
    
    // Render technical details
    renderTechnicalDetails(data.streaming_technical_details);
    
    hideLoading();
}

// Render video formats
function renderFormats(formatsData) {
    const container = document.getElementById('formatsContainer');
    container.innerHTML = '';
    
    if (!formatsData || (!formatsData.video_formats && !formatsData.audio_formats)) {
        container.innerHTML = `
            <div class="no-formats">
                <i class="fas fa-exclamation-triangle"></i>
                <p>No formats available for educational demonstration.</p>
            </div>
        `;
        return;
    }
    
    // Render video formats grouped by quality
    for (const [qualityLabel, formats] of Object.entries(formatsData.video_formats || {})) {
        formats.forEach(format => {
            const formatCard = createFormatCard(format, qualityLabel, 'video');
            container.appendChild(formatCard);
        });
    }
    
    // Render audio formats
    (formatsData.audio_formats || []).forEach(format => {
        const formatCard = createFormatCard(format, 'Audio', 'audio');
        container.appendChild(formatCard);
    });
    
    // Add educational note
    const educationalNote = document.createElement('div');
    educationalNote.className = 'educational-note';
    educationalNote.innerHTML = `
        <p><i class="fas fa-info-circle"></i> 
        <strong>Educational Demonstration:</strong> 
        This shows how streaming platforms encode multiple quality levels for adaptive streaming.</p>
    `;
    container.appendChild(educationalNote);
}

// Create format card HTML
function createFormatCard(format, qualityLabel, type) {
    const card = document.createElement('div');
    card.className = 'format-card';
    
    // Determine if this is the recommended format for selected quality
    const isRecommended = (type === 'video' && qualityLabel.includes(selectedQuality)) || 
                         (type === 'audio' && selectedQuality === 'audio');
    
    if (isRecommended) {
        card.classList.add('featured');
    }
    
    // Format details
    const codecInfo = format.vcodec !== 'none' ? 
        `Video: ${format.vcodec || 'N/A'}, Audio: ${format.acodec || 'N/A'}` :
        `Audio: ${format.acodec || 'N/A'}`;
    
    const fileSize = format.filesize ? formatFileSize(format.filesize) : 'Unknown';
    const extension = format.ext || 'mp4';
    const resolution = format.resolution || 'N/A';
    const fps = format.fps || 'N/A';
    
    card.innerHTML = `
        <div class="format-header">
            <span class="format-quality">${qualityLabel}</span>
            <span class="format-size">${fileSize}</span>
        </div>
        <div class="format-details">
            <div class="detail-item">
                <span class="detail-label">Format:</span>
                <span class="detail-value">${extension.toUpperCase()}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Resolution:</span>
                <span class="detail-value">${resolution}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Codecs:</span>
                <span class="detail-value">${codecInfo}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">FPS:</span>
                <span class="detail-value">${fps}</span>
            </div>
            ${format.protocol ? `
            <div class="detail-item">
                <span class="detail-label">Protocol:</span>
                <span class="detail-value">${format.protocol}</span>
            </div>` : ''}
        </div>
        <button class="btn-download" data-format-id="${format.format_id}" data-type="${type}">
            <i class="fas fa-download"></i>
            ${isRecommended ? 'Download Recommended' : 'Download Format'}
            ${type === 'audio' ? ' (Audio Only)' : ''}
        </button>
    `;
    
    // Add download event listener
    const downloadBtn = card.querySelector('.btn-download');
    downloadBtn.addEventListener('click', () => handleDownload(format.format_id, type));
    
    return card;
}

// Render technical details
function renderTechnicalDetails(techDetails) {
    const container = document.getElementById('technicalInfo');
    container.innerHTML = '';
    
    if (!techDetails) return;
    
    const details = [
        {
            title: 'Adaptive Streaming',
            value: techDetails.adaptive_formats ? 'Supported' : 'Not Supported',
            description: 'Multiple quality levels available'
        },
        {
            title: 'DASH Manifest',
            value: techDetails.has_dash_manifest ? 'Detected' : 'Not Detected',
            description: 'Dynamic Adaptive Streaming over HTTP'
        },
        {
            title: 'HLS Protocol',
            value: techDetails.has_hls ? 'Detected' : 'Not Detected',
            description: 'HTTP Live Streaming'
        },
        {
            title: 'Educational Note',
            value: 'Technical Demo',
            description: 'This demonstrates how streaming platforms serve content'
        }
    ];
    
    details.forEach(detail => {
        const item = document.createElement('div');
        item.className = 'tech-item';
        item.innerHTML = `
            <h4>${detail.title}</h4>
            <p><strong>${detail.value}</strong> - ${detail.description}</p>
        `;
        container.appendChild(item);
    });
}

// Handle quality selection
function setupQualitySelector() {
    const qualityButtons = document.querySelectorAll('.quality-btn');
    
    qualityButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Update active state
            qualityButtons.forEach(btn => btn.classList.remove('active'));
            button.classList.add('active');
            
            // Update selected quality
            selectedQuality = button.dataset.quality;
            
            // Re-render formats with new selection
            if (currentVideoData) {
                renderFormats(currentVideoData.formats_by_quality);
            }
        });
    });
}

// Handle video download
async function handleDownload(formatId, type) {
    if (!currentVideoData || !videoUrlInput.value.trim()) {
        showError('Please analyze a video first.');
        return;
    }
    
    // Show educational confirmation
    if (!confirm(
        'EDUCATIONAL PURPOSE NOTICE:\n\n' +
        'You may only download content that you:\n' +
        '• Personally created and own\n' +
        '• Have explicit permission to download\n' +
        '• Are authorized to use\n\n' +
        'Do you confirm you have the right to download this content?'
    )) {
        return;
    }
    
    const url = videoUrlInput.value.trim();
    const quality = type === 'audio' ? 'audio' : selectedQuality;
    
    try {
        // Show download in progress
        const downloadBtn = event.target;
        const originalText = downloadBtn.innerHTML;
        downloadBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Preparing...';
        downloadBtn.disabled = true;
        
        // Construct download URL
        const downloadUrl = `${API_BASE_URL}/api/download?url=${encodeURIComponent(url)}&format_id=${formatId}&quality=${quality}`;
        
        // Create temporary link for download
        const link = document.createElement('a');
        link.href = downloadUrl;
        link.download = `educational_demo_${quality}.${type === 'audio' ? 'mp3' : 'mp4'}`;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        
        // Add educational headers note
        link.setAttribute('data-educational', 'true');
        
        // Trigger download
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        // Log educational download (for demonstration)
        console.log('Educational download initiated:', {
            url: url,
            formatId: formatId,
            quality: quality,
            type: type,
            timestamp: new Date().toISOString(),
            purpose: 'educational_demonstration'
        });
        
        // Show success message
        setTimeout(() => {
            alert(
                'Download initiated for educational demonstration.\n\n' +
                'Technical Details:\n' +
                `• Quality: ${quality}\n` +
                `• Type: ${type}\n` +
                `• Format ID: ${formatId}\n\n` +
                'Note: This simulates how streaming platforms handle downloads.'
            );
            
            // Reset button
            downloadBtn.innerHTML = originalText;
            downloadBtn.disabled = false;
        }, 1000);
        
    } catch (error) {
        console.error('Download error:', error);
        showError('Failed to initiate download. Please try again.');
        
        // Reset button
        const downloadBtn = event.target;
        downloadBtn.innerHTML = '<i class="fas fa-download"></i> Download Format';
        downloadBtn.disabled = false;
    }
}

// Fetch video information
async function fetchVideoInfo() {
    const url = videoUrlInput.value.trim();
    
    // Validate URL
    if (!url) {
        showError('Please enter a video URL.');
        return;
    }
    
    // Basic URL validation
    try {
        new URL(url);
    } catch (error) {
        showError('Please enter a valid URL.');
        return;
    }
    
    // Show educational notice
    showEducationalNotice();
    
    // Show loading state
    showLoading();
    
    try {
        // Call backend API
        const response = await fetch(
            `${API_BASE_URL}/api/extract?url=${encodeURIComponent(url)}`,
            {
                method: 'GET',
                headers: {
                    'Accept': 'application/json',
                    'X-Educational-Purpose': 'true'
                }
            }
        );
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `API Error: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Store video data
        currentVideoData = data;
        
        // Display video information
        showVideoInfo(data);
        
    } catch (error) {
        console.error('Fetch error:', error);
        showError(`Failed to analyze video: ${error.message}`);
    }
}

// Modal functions
function showLegalModal() {
    document.getElementById('legalModal').classList.remove('hidden');
}

function showTechnicalModal() {
    document.getElementById('technicalModal').classList.remove('hidden');
}

function closeModal() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.classList.add('hidden');
    });
}

// Initialize the application
function init() {
    // Set up event listeners
    fetchBtn.addEventListener('click', fetchVideoInfo);
    
    // Allow Enter key to trigger fetch
    videoUrlInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') {
            fetchVideoInfo();
        }
    });
    
    // Set up quality selector
    setupQualitySelector();
    
    // Close modal when clicking outside
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (event) => {
            if (event.target === modal) {
                closeModal();
            }
        });
    });
    
    // Show educational notice on load
    setTimeout(showEducationalNotice, 1000);
    
    // Log educational usage
    console.log(
        '%cEducational Video Streaming Demo\n%cFOR EDUCATIONAL PURPOSES ONLY\n\n' +
        'This application demonstrates:\n' +
        '• Video streaming architecture\n' +
        '• Format extraction techniques\n' +
        '• Adaptive bitrate streaming\n\n' +
        'Only use with content you own or have permission to download.',
        'color: #3498db; font-size: 16px; font-weight: bold;',
        'color: #e74c3c; font-size: 12px;'
    );
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', init);