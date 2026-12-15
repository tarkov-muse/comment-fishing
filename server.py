"""YouTubeライブのコメントを取得してブラウザ画面に流すサーバー。
使い方:
  pip install requests
  YOUTUBE_API_KEY=xxxx VIDEO_ID=yyyy python server.py
  ブラウザで http://localhost:8000 を開く（OBSのブラウザソースにも可）
APIキーは Google Cloud Console で YouTube Data API v3 を有効化して取得。
"""
import os, json, time, threading, queue
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler

API_KEY = os.environ["YOUTUBE_API_KEY"]
VIDEO_ID = os.environ["VIDEO_ID"]
clients = []

def get_live_chat_id():
    r = requests.get("https://www.googleapis.com/youtube/v3/videos",
        params={"part": "liveStreamingDetails", "id": VIDEO_ID, "key": API_KEY}, timeout=10)
    items = r.json().get("items", [])
    return items[0]["liveStreamingDetails"]["activeLiveChatId"]

def poll():
    chat_id = get_live_chat_id()
    page = None
    while True:
        params = {"liveChatId": chat_id, "part": "snippet,authorDetails", "key": API_KEY}
        if page: params["pageToken"] = page
        r = requests.get("https://www.googleapis.com/youtube/v3/liveChat/messages", params=params, timeout=10)
        data = r.json()
        page = data.get("nextPageToken")
        for item in data.get("items", []):
            a = item["authorDetails"]
            msg = {"id": a["channelId"], "name": a["displayName"],
                   "icon": a["profileImageUrl"],
                   "text": item["snippet"].get("displayMessage", "")}
            for q in list(clients):
                q.put(msg)
        time.sleep(max(2, data.get("pollingIntervalMillis", 5000) / 1000))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/events":
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            q = queue.Queue(); clients.append(q)
            try:
                while True:
                    msg = q.get()
                    self.wfile.write(f"data: {json.dumps(msg, ensure_ascii=False)}\n\n".encode())
                    self.wfile.flush()
            except Exception:
                clients.remove(q)
        else:
            with open(os.path.join(os.path.dirname(__file__), "index.html"), "rb") as f:
                body = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)
    def log_message(self, *a): pass

if __name__ == "__main__":
    threading.Thread(target=poll, daemon=True).start()
    print("http://localhost:8000 を開いてね")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
