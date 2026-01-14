import subprocess
import os
from app.db import get_rtsp_url

def register_socket_routes(sock):
    """Register WebSocket routes."""
    
    @sock.route('/stream')
    def stream(ws):
        """WebSocket endpoint for video streaming."""
        rtsp_url = get_rtsp_url()
        
        if not rtsp_url:
            ws.send(b'Error: No RTSP URL configured')
            return
        
        # FFmpeg command to convert RTSP to MPEG1 video
        ffmpeg_cmd = [
            'ffmpeg',
            '-i', rtsp_url,
            '-f', 'mpegts',
            '-codec:v', 'mpeg1video',
            '-s', '640x480',
            '-b:v', '1000k',
            '-bf', '0',
            '-r', '30',
            '-codec:a', 'mp2',
            '-ar', '44100',
            '-ac', '1',
            '-b:a', '128k',
            '-'
        ]
        
        try:
            # Start FFmpeg process
            process = subprocess.Popen(
                ffmpeg_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                bufsize=10**8
            )
            
            # Stream data to WebSocket
            while True:
                data = process.stdout.read(1024)
                if not data:
                    break
                
                try:
                    ws.send(data)
                except Exception as e:
                    print(f"WebSocket send error: {e}")
                    break
            
        except Exception as e:
            print(f"FFmpeg error: {e}")
            ws.send(f'Error: {str(e)}'.encode())
        finally:
            if process:
                process.kill()
                process.wait()
