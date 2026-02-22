from pytubefix import YouTube
from pytubefix.exceptions import PytubeFixError
import os


def download(link: str, output_path: str = ".") -> bool:
    try:
        yt = YouTube(link)
        
        print(f"\nTitle: {yt.title}")
        print(f"Author: {yt.author}")
        print(f"Length: {yt.length // 60} min {yt.length % 60} sec")
        
        stream = yt.streams.get_highest_resolution()
        print(f"Selected: {stream.resolution} ({stream.filesize_mb:.1f} MB) - progressive mp4 (video+audio)")
        
        confirm = input("Download ts? [Y/n]: ").strip().lower()
        if confirm not in ("", "y", "yes"):
            print("Download cancelled.")
            return False
        
        print(f"Downloading to: {os.path.abspath(output_path)}")
        stream.download(output_path=output_path)
        print("Downloaded successfully!\n")
        return True
        
    except PytubeFixError as e:
        print(f"YouTube/pytubefix error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    
    return False


def main():
    print("=== Interactive YouTube Downloader (pytubefix) ===")
    print("Enter YouTube links one by one.")
    print("Type 'q' or 'quit' to exit.")
    print("Leave folder blank to save in current directory.\n")
    
    while True:
        link = input("YouTube link (or q to quit): ").strip()
        
        if link.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            break
            
        if not link:
            print("No link entered. Try again.")
            continue
            
        default_path = "."
        folder = input(f"Save folder [Enter = current dir]: ").strip()
        output_path = folder if folder else default_path
        
        if output_path != "." and not os.path.exists(output_path):
            try:
                os.makedirs(output_path)
                print(f"Created folder: {output_path}")
            except Exception as e:
                print(f"Cannot create folder: {e}")
                output_path = "." 
        
        download(link, output_path)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user. Exiting cleanly.")