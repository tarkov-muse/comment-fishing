# comment-fishing

A tiny overlay for YouTube Live streams: when a viewer comments, their
channel icon appears in a little fishing pond on screen, casts a line,
and earns points for the fish it catches. A live ranking shows the top
anglers. Designed to run locally and be captured as an OBS browser
source — no hosting cost beyond your own PC.

YouTubeライブのコメント連動オーバーレイです。視聴者がコメントすると
その人のアイコンが釣り池に現れて釣りをし、釣れた魚でポイントが入り、
ランキングが表示されます。自分のPCで動かしてOBSのブラウザソースに
載せる想定で、維持費は電気代だけです。

## Features

- Commenter icons appear, wander, and fish automatically
- Speech bubbles show each comment for a few seconds
- Fish are worth different points (rare whale = 50pt); live top ranking
- Demo mode with fake comments — no API key needed to try it
- Runs locally; respects the YouTube API polling interval

## Try the demo

Open `index.html` in a browser and add `?demo=1` to the URL.

## Use it on a real stream

1. Create a project in Google Cloud Console, enable the YouTube Data
   API v3, and create an API key (free quota is plenty for one stream).
2. `pip install requests`
3. Set `YOUTUBE_API_KEY` to your API key and `VIDEO_ID` to your live
   stream's video ID, then run `python server.py`.
4. Open `http://localhost:8000` and add it as a browser source in OBS.

Never commit your API key to this repository.

## License

MIT
