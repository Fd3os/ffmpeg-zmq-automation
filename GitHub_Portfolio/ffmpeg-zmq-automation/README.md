# FFmpeg Real-time Filter Automation via ZeroMQ

This repository provides a professional solution for controlling FFmpeg video filters in real-time without restarting the stream. It utilizes the `zmq` filter in FFmpeg combined with a Python-based ZeroMQ controller.

## 🚀 Overview

In many production environments, you need to update watermarks, text overlays, or filter parameters dynamically. Traditional methods require restarting the source, leading to downtime and user disconnects. This tool solves that by establishing a persistent socket between your application and the running FFmpeg process.

## 🏗️ Key Features

- **Real-time Re-initialization:** Instantly update filter parameters (e.g., `drawtext`, `overlay`) via socket commands.
- **Resolution-Agnostic Math:** Uses dynamic FFmpeg expressions (`w`, `h`, `tw`, `th`) for perfect positioning across different video resolutions.
- **Low Overhead:** Built on ZeroMQ (ZMQ) for high-performance, low-latency messaging.
- **Safe Execution:** Implements a REQ/REP pattern to ensure commands are received and acknowledged.

## 🛠️ Usage

### 1. Start the FFmpeg Pipeline
Run FFmpeg with the `zmq` filter enabled:
```bash
ffmpeg -i input.mp4 -vf "zmq,drawtext=fontfile=arial.ttf:text='Watermark':x=10:y=10" -f flv rtmp://localhost/live
```

### 2. Send Updates via Python
Run the controller to update the text or position:
```bash
python run_generator.py "Parsed_drawtext_0 reinit 'text=New_User_ID:x=w-tw-20:y=h-th-20'"
```

## 📜 Repository Structure

- `run_generator.py`: The core Python script for sending ZMQ commands.
- `setup.md`: Detailed instructions for compiling FFmpeg with ZMQ support.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to check the issues page.

---
**Developer:** Ali Mythem
**Specialization:** Senior Software Engineer | Backend Architect
