# Smile Detection Camera 📸😊

[![GitHub repo](https://img.shields.io/badge/GitHub-Smile--Detection--Camera-blue?logo=github)](https://github.com/naakaarafr/Smile-Detection-Camera)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

An intelligent camera application that automatically captures photos when it detects genuine smiles using computer vision and facial landmark detection.

## Features

- **Real-time smile detection** using MediaPipe Face Mesh
- **Automatic photo capture** when a smile is detected
- **Smart filtering** to prevent false positives and photo spam
- **Visual feedback** with on-screen metrics and status indicators
- **Audio notifications** when photos are taken
- **Mirror mode** for natural selfie experience
- **Timestamped filenames** for easy organization

## How It Works

The application uses MediaPipe's Face Mesh model to detect facial landmarks and analyzes mouth geometry to identify smiles:

1. **Face Detection**: Locates faces in the camera feed
2. **Landmark Analysis**: Extracts precise mouth corner and lip positions
3. **Smile Calculation**: Computes smile ratio and corner elevation
4. **Consistency Check**: Requires sustained smiling (5+ frames) to avoid accidental captures
5. **Photo Capture**: Automatically saves timestamped images with audio feedback

### Smile Detection Algorithm

The system uses multiple criteria for accurate smile detection:
- **Smile Ratio**: Width-to-height ratio of the mouth (threshold: 4.0)
- **Corner Elevation**: Upward movement of mouth corners (threshold: 2.0)
- **Frame Consistency**: Must maintain smile for 5 consecutive frames
- **Cooldown Period**: 3-second delay between photos to prevent spam

## Requirements

### System Requirements
- **Operating System**: Windows (for `winsound` audio notifications)
- **Python**: 3.7 or higher
- **Camera**: Working webcam or external camera

### Dependencies

```bash
pip install opencv-python mediapipe
```

**Required packages:**
- `opencv-python` (cv2) - Camera handling and image processing
- `mediapipe` - Face mesh detection and landmark analysis
- `winsound` - Audio notifications (Windows built-in)
- `time` - Timestamps and timing control (Python built-in)

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/naakaarafr/Smile-Detection-Camera.git
   cd Smile-Detection-Camera
   ```

2. **Install dependencies**:
   ```bash
   pip install opencv-python mediapipe
   ```

3. **Ensure camera access** is available on your system

4. **Run the application**:
   ```bash
   python smiling_face.py
   ```

## Usage

### Starting the Application

```bash
python smiling_face.py
```

### Controls

- **ESC**: Exit the application
- **Just smile!**: The camera automatically captures photos when it detects a genuine smile

### On-Screen Information

The application displays real-time feedback:
- **Smile Ratio**: Current mouth width-to-height ratio
- **Elevation**: Mouth corner elevation measurement
- **Smile Frames**: Consecutive frames with smile detected
- **Status Messages**: 
  - "Smile to take photo" (waiting for smile)
  - "SMILING! :)" (smile detected, building consistency)
  - "PHOTO TAKEN!" (photo successfully captured)
  - "No face detected" (position yourself in frame)

### Photo Output

Photos are automatically saved in the application directory with filenames like:
```
smile_selfie_20241215_143052.jpg
```

## Configuration

You can modify these parameters in the code:

```python
# Timing settings
photo_cooldown = 3  # Seconds between photos
required_smile_frames = 5  # Consecutive frames needed

# Detection sensitivity
min_detection_confidence = 0.7  # Face detection threshold
min_tracking_confidence = 0.7   # Face tracking threshold

# Smile thresholds
smile_threshold = 4.0      # Smile ratio threshold
elevation_threshold = 2.0  # Corner elevation threshold
```

### Adjusting Sensitivity

- **More sensitive**: Lower the `smile_threshold` and `elevation_threshold`
- **Less sensitive**: Increase these values
- **Faster capture**: Reduce `required_smile_frames`
- **More deliberate**: Increase `required_smile_frames`

## Troubleshooting

### Common Issues

**Camera not opening:**
- Check if another application is using the camera
- Try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` for external cameras
- Ensure camera permissions are granted

**No face detection:**
- Ensure adequate lighting
- Position yourself clearly in the camera frame
- Check if `min_detection_confidence` needs to be lowered

**Smile not detected:**
- Check the real-time metrics on screen
- Smile more broadly or hold the smile longer
- Adjust thresholds if needed for your facial structure

**Audio not working:**
- Audio notifications are Windows-specific
- The application will continue working without sound
- Check system volume and audio settings

### Performance Tips

- **Good lighting** improves face detection accuracy
- **Stable positioning** helps with consistent landmark tracking
- **Clear background** can improve detection reliability
- **Direct camera view** works better than extreme angles

## Technical Details

### Architecture

```
Camera Input → Face Detection → Landmark Analysis → Smile Detection → Photo Capture
     ↓              ↓               ↓                ↓               ↓
  OpenCV      MediaPipe        Geometry         Thresholding    File I/O
                              Calculation       & Filtering    & Audio
```

### Key Components

- **Face Mesh**: MediaPipe's 468 facial landmark model
- **Landmark Points Used**:
  - Mouth corners: Points 61, 291
  - Upper lip: Points 12, 15  
  - Lower lip: Points 16, 17
- **Mirror Effect**: Horizontal flip for natural selfie experience
- **Cooldown System**: Prevents photo spam and allows natural interaction

### File Structure

```
Smile-Detection-Camera/
├── smiling_face.py          # Main application
├── README.md               # This documentation
├── LICENSE                 # MIT License
└── smile_selfie_*.jpg      # Generated photos
```

## Future Enhancements

Potential improvements for the project:
- Cross-platform audio support (macOS, Linux)
- GUI interface with settings panel
- Multiple face support
- Photo preview and deletion options
- Integration with cloud storage
- Expression variety (wink detection, etc.)
- Video recording capabilities

## Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository** on GitHub
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit your changes**: `git commit -m 'Add amazing feature'`
4. **Push to the branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Areas for contribution:
- Cross-platform compatibility (macOS, Linux audio support)
- UI enhancements and GUI interface
- Additional facial expressions detection
- Performance optimizations
- Better photo management features
- Integration with cloud storage

Please ensure your code follows the existing style and includes appropriate documentation.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Third-party acknowledgments
This project uses the following open-source libraries:
- **MediaPipe** by Google (Apache License 2.0)
- **OpenCV** (Apache License 2.0)

## Acknowledgments

- **MediaPipe** by Google for facial landmark detection capabilities
- **OpenCV** for comprehensive computer vision tools
- The computer vision community for smile detection research and techniques
- Contributors and users who help improve this project

---

**Star ⭐ this repository if you found it helpful!**

For issues, feature requests, or questions, please visit our [GitHub Issues](https://github.com/naakaarafr/Smile-Detection-Camera/issues) page.
