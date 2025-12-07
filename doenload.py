import yt_dlp
import os

def download():
    url = input("Enter YouTube Video or Playlist URL: ").strip()
    output_folder = input("Enter output folder (default: downloads): ").strip() or "downloads"

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    is_playlist = "list=" in url

    ydl_opts = {
        'format': 'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<=720]+bestaudio/best',
        'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
        'noplaylist': not is_playlist,
        'progress_hooks': [progress_hook],
        'merge_output_format': 'mp4',
        'ignoreerrors': True,
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            if is_playlist:
                print("Detected a playlist. Downloading the full playlist...")
            else:
                print("Detected a single video. Downloading the video...")
            ydl.download([url])
    except Exception as e:
        print(f"An error occurred: {e}")

def progress_hook(d):
    if d['status'] == 'downloading':
        print(f"Downloading: {d.get('filename', 'video')} - {d.get('_percent_str', '0%')} at {d.get('_speed_str', '0KiB/s')}")
    elif d['status'] == 'finished':
        print(f"Finished downloading: {d.get('filename', 'video')}")

if __name__ == "__main__":
    download()
