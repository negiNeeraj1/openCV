import cv2

def play_avi_file(file_path):
    # Open the video file
    cap = cv2.VideoCapture(file_path)
    
    # Check if the file was opened successfully
    if not cap.isOpened():
        print(f"Error: Could not open video file {file_path}")
        return
    
    # Get video properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"Video Properties:")
    print(f"Resolution: {width}x{height}")
    print(f"FPS: {fps}")
    print(f"Total Frames: {frame_count}")
    
    # Play the video
    try:
        while cap.isOpened():
            ret, frame = cap.read()
            
            # If frame is read correctly ret is True
            if not ret:
                print("End of video or error reading frame.")
                break
            
            # Display the frame
            cv2.imshow('Video Player', frame)
            
            # Press 'q' to exit, adjust wait time to control playback speed
            # For normal speed, use: int(1000/fps)
            if cv2.waitKey(25) & 0xFF == ord('q'):
                break
    
    finally:
        # Release resources
        cap.release()
        cv2.destroyAllWindows()

# Example usage
if __name__ == "__main__":
    # Replace with your AVI file path
    video_file = "output.avi"
    play_avi_file(video_file)