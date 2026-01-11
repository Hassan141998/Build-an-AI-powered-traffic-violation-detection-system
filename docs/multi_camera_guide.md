# Complete Guide to Multiple Camera Connections

This system supports connecting multiple cameras simultaneously. Each camera runs in its own process or thread to ensure high performance.

## 1. Supported Camera Types
- **USB Webcams**: Connect via USB. Accessed via index `0`, `1`, `2`, etc.
- **RTSP Streams**: IP Cameras. URL format: `rtsp://username:password@ip_address:port/stream_path`
- **Video Files**: Pre-recorded footage for testing. Path: `path/to/video.mp4`

## 2. Configuration (`ai_engine/config.py` or Database)
To add cameras, you can currently modify the `main.py` to instantiate multiple `VideoStream` objects, or more robustly, use the Database (Camera Management implementation).

### Adding Cameras via Database (Recommended)
1.  Start the Backend API (`uvicorn backend.main:app --reload`).
2.  Use the Dashboard or API (`POST /cameras/`) to register a new camera.
    ```json
    {
      "name": "Street Cam 1",
      "source": "rtsp://192.168.1.100/live",
      "location": "Main St. Intersection"
    }
    ```
3.  Restart the AI Engine. It should fetch the list of active cameras from the API and start processing threads for each.

## 3. Connecting Hardware
1.  **USB Hubs**: If using multiple USB cams, ensure your USB bus has enough bandwidth.
2.  **Network Switch**: For RTSP cameras, ensure a gigabit switch is used if running 4+ HD streams.

## 4. Troubleshooting
- **Lag/Delay**: Reduce RTSP resolution or FPS. Use `TCP` instead of `UDP` for RTSP transport if artifacts appear.
- **Connection Failed**: Verify IP reachability. Use VLC Media Player to test the RTSP URL first.
