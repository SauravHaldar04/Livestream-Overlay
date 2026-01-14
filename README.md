# RTSP Livestream Overlay Application

A web application that plays RTSP livestream video and allows users to add, manage, and display custom text/image overlays in real-time.

## Features

- **Real-time RTSP video streaming** via WebSocket using FFmpeg transcoding
- **Drag and resize overlays** on top of the video stream
- **Text and image overlays** with persistent storage in MongoDB
- **Low-latency streaming** using MPEG1 video codec and JSMpeg player
- **RESTful API** for overlay management (CRUD operations)

## Technology Stack

### Backend
- Python Flask
- flask-sock (WebSockets)
- pymongo (MongoDB driver)
- FFmpeg (video transcoding)

### Frontend
- React.js
- JSMpeg (video decoding)
- react-rnd (drag/resize)
- Axios (API requests)

### Database
- MongoDB Atlas

## Project Structure

```
/livestream_overlay
├── /client                 # React Frontend
│   ├── /src
│   │   ├── /components
│   │   │   ├── VideoPlayer.jsx
│   │   │   ├── OverlayLayer.jsx
│   │   │   ├── OverlayItem.jsx
│   │   │   └── Controls.jsx
│   │   ├── /context
│   │   │   └── AppContext.js
│   │   ├── App.jsx
│   │   └── index.js
│   ├── package.json
│   └── .env
├── /server                 # Flask Backend
│   ├── /app
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── sockets.py
│   │   └── db.py
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 14+
- MongoDB (local or Atlas)
- FFmpeg installed (for local development)

### Backend Setup

1. Navigate to the server directory:
```bash
cd server
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file:
```bash
MONGO_URI=mongodb://localhost:27017/
PORT=5000
```

5. Run the server:
```bash
python app.py
```

### Frontend Setup

1. Navigate to the client directory:
```bash
cd client
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env` file:
```bash
REACT_APP_API_URL=http://localhost:5000
REACT_APP_WS_URL=ws://localhost:5000
```

4. Start the development server:
```bash
npm start
```

The application will open at `http://localhost:3000`.

## Usage

1. **Set RTSP URL**: Click the "RTSP URL" button and enter your RTSP stream URL (e.g., `rtsp://your-stream-url`)
2. **Add Text Overlay**: Click "Add Text", enter your text, and press Add
3. **Add Image Overlay**: Click "Add Image", enter an image URL, and press Add
4. **Move Overlays**: Click and drag any overlay to reposition it
5. **Resize Overlays**: Drag the corners/edges of an overlay to resize
6. **Delete Overlays**: Click the × button on any overlay to remove it

## API Endpoints

### Overlays
- `GET /overlays` - Get all overlays
- `POST /overlays` - Create a new overlay
- `PUT /overlays/<id>` - Update an overlay
- `DELETE /overlays/<id>` - Delete an overlay

### Settings
- `GET /settings/rtsp` - Get RTSP URL
- `POST /settings/rtsp` - Update RTSP URL

### WebSocket
- `WS /stream` - Video stream endpoint

## Deployment

### Backend (Render/Railway)
1. Connect your repository
2. Set Root Directory to `/server`
3. Add environment variable: `MONGO_URI=<your-mongodb-atlas-uri>`
4. Deploy (Dockerfile will handle FFmpeg installation)

### Frontend (Vercel)
1. Connect your repository
2. Set Root Directory to `/client`
3. Add environment variables:
   - `REACT_APP_API_URL=<your-backend-url>`
   - `REACT_APP_WS_URL=<your-backend-ws-url>`
4. Deploy

### MongoDB Atlas
1. Create a cluster at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Get your connection string
3. Add it to your backend environment variables

## Testing with Sample RTSP Stream

For testing, you can use:
- VLC Media Player to create a local RTSP stream
- Public RTSP test streams (search online for "public RTSP test streams")
- Your own IP camera RTSP URL

## License

MIT
