import subprocess
import sys

def run_command(command, output_file=None):
    print(f"[*] Running: {' '.join(command)}")
    try:
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                result = subprocess.run(command, stdout=f, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='ignore')
                if result.returncode != 0:
                    print(f"[!] Error in yt-dlp/subprocess: {result.stderr}")
        else:
            result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='ignore')
            if result.returncode == 0:
                print(result.stdout)
            else:
                print(f"[!] Error executing {' '.join(command)}:\n{result.stderr}")
    except Exception as e:
        print(f"[!] Exception running command: {e}")

def main():
    try:
        with open('url.txt', 'r', encoding='utf-8') as f:
            url = f.read().strip()
    except FileNotFoundError:
        print("[!] url.txt not found. Please create it and put the target TikTok URL in it.")
        return

    print(f"=== Starting Automation Pipeline for: {url} ===")

    print("\n--- 1. Fetching Profile Data ---")
    run_command([sys.executable, "dump_tiktok.py"])

    username = url.rstrip('/').split('@')[-1].split('?')[0]
    import os
    os.makedirs(username, exist_ok=True)
    
    print("\n--- 4. Scraping Video Metadata with yt-dlp ---")
    print(f"Fetching the latest 15 videos using yt-dlp for {username}...")
    run_command([sys.executable, "-m", "yt_dlp", "--dump-json", "--playlist-end", "15", url], output_file=f"{username}/yt_dlp_out.json")

    print("\n--- 5. Parsing yt-dlp Output ---")
    run_command([sys.executable, "parse_tiktok_yt_dlp.py"])

    print("\n--- 6. Generating Final Report ---")
    run_command([sys.executable, "update_txt.py"])

    print("\n=== Pipeline Execution Completed ===")

if __name__ == "__main__":
    main()
