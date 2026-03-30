import zmq
import sys
import time

# Professional FFmpeg ZMQ Real-time Filter Controller
# This script demonstrates real-time communication with FFmpeg via ZeroMQ

def send_command(message):
    context = zmq.Context()
    # FFmpeg expects a REQ/REP pattern for the zmq filter
    socket = context.socket(zmq.REQ)
    socket.connect("tcp://localhost:5555")
    
    print(f"Sending command: {message}")
    socket.send_string(message)
    
    # Wait for the response from FFmpeg
    reply = socket.recv_string()
    print(f"Received reply: {reply}")

if __name__ == "__main__":
    # Example: Move the watermark (drawtext filter) to a new position
    # The command structure for FFmpeg's drawtext re-init is:
    # Parsed_drawtext_0 reinit 'x=w-tw-10:y=h-th-10:text=AliMythem_User_123456'
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
    else:
        # Default: reposition to bottom-right with high-res math
        command = "Parsed_drawtext_0 reinit 'x=w-tw-20:y=h-th-20'"
        
    send_command(command)
