import cv2
import mediapipe as mp
import time
import winsound

# Initialize variables
last_photo_time = 0
photo_cooldown = 3  # 3 seconds between photos to avoid spam

# Initialize MediaPipe Face Mesh
face_mesh = mp.solutions.face_mesh.FaceMesh(
    refine_landmarks=True,
    min_detection_confidence=0.7,  # Increased for better accuracy
    min_tracking_confidence=0.7
)

# Initialize camera
camera = cv2.VideoCapture(0)

# Check if camera opened successfully
if not camera.isOpened():
    print("Error: Could not open camera")
    exit()

print("Smile Detection Camera Started!")
print("Press ESC to exit")
print("Smile to take a photo automatically!")
print("Adjusting smile detection - look at the smile ratio to calibrate")

# Variables to track smile consistency
smile_frames = 0
required_smile_frames = 5  # Need to smile for 5 consecutive frames

while True:
    ret, image = camera.read()
    if not ret:
        print("Error: Could not read from camera")
        break
    
    # Flip image horizontally for mirror effect
    image = cv2.flip(image, 1)
    fh, fw, _ = image.shape
    
    # Convert BGR to RGB for MediaPipe
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Process the image
    output = face_mesh.process(rgb_image)
    landmark_points = output.multi_face_landmarks
    
    smile_detected = False
    
    if landmark_points:
        landmarks = landmark_points[0].landmark
        
        # Get more accurate mouth landmarks for smile detection
        # Left mouth corner (61), right mouth corner (291)
        # Upper lip points (12, 15), lower lip points (16, 17)
        left_mouth = landmarks[61]
        right_mouth = landmarks[291]
        upper_lip_left = landmarks[12]
        upper_lip_right = landmarks[15]
        lower_lip_left = landmarks[16]
        lower_lip_right = landmarks[17]
        
        # Convert to pixel coordinates
        left_x = int(left_mouth.x * fw)
        left_y = int(left_mouth.y * fh)
        right_x = int(right_mouth.x * fw)
        right_y = int(right_mouth.y * fh)
        
        upper_left_y = int(upper_lip_left.y * fh)
        upper_right_y = int(upper_lip_right.y * fh)
        lower_left_y = int(lower_lip_left.y * fh)
        lower_right_y = int(lower_lip_right.y * fh)
        
        # Calculate mouth dimensions
        mouth_width = abs(right_x - left_x)
        mouth_height = abs((lower_left_y + lower_right_y) / 2 - (upper_left_y + upper_right_y) / 2)
        
        # Calculate mouth corner elevation (smiling raises the corners)
        corner_elevation = abs(left_y + right_y) / 2
        mouth_center_y = (upper_left_y + upper_right_y + lower_left_y + lower_right_y) / 4
        elevation_diff = mouth_center_y - corner_elevation
        
        # Multiple smile indicators
        smile_ratio = mouth_width / mouth_height if mouth_height > 0 else 0
        
        # Draw mouth landmarks for debugging
        cv2.circle(image, (left_x, left_y), 3, (0, 255, 0), -1)
        cv2.circle(image, (right_x, right_y), 3, (0, 255, 0), -1)
        
        # Display metrics for debugging/calibration
        cv2.putText(image, f"Smile Ratio: {smile_ratio:.2f}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(image, f"Elevation: {elevation_diff:.1f}", (10, 55), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(image, f"Smile Frames: {smile_frames}", (10, 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Improved smile detection with multiple criteria
        smile_threshold = 4.0  # Increased threshold
        elevation_threshold = 2.0  # Corners should be elevated
        
        if smile_ratio > smile_threshold and elevation_diff > elevation_threshold:
            smile_frames += 1
            cv2.putText(image, "SMILING! :)", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Only take photo after consistent smiling
            if smile_frames >= required_smile_frames:
                smile_detected = True
        else:
            smile_frames = 0  # Reset if not smiling
            cv2.putText(image, "Smile to take photo", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        
        # Take photo only after consistent smile detection
        if smile_detected:
            current_time = time.time()
            if current_time - last_photo_time > photo_cooldown:
                # Generate filename with timestamp - save in current folder
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"smile_selfie_{timestamp}.jpg"
                
                # Save the photo in current directory
                cv2.imwrite(filename, image)
                print(f"Photo saved: {filename}")
                
                # Play sound
                try:
                    winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS)
                except:
                    try:
                        winsound.Beep(800, 200)
                    except:
                        print("Could not play sound")
                
                last_photo_time = current_time
                smile_frames = 0  # Reset after taking photo
                
                # Show photo taken indicator
                cv2.putText(image, "PHOTO TAKEN!", (10, 140), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    
    else:
        # No face detected
        smile_frames = 0
        cv2.putText(image, "No face detected", (10, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    
    # Display the image
    cv2.imshow("Auto Selfie for Smiling", image)
    
    # Check for exit key
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC key
        break

# Cleanup
camera.release()
cv2.destroyAllWindows()
print("Camera closed. Goodbye!")