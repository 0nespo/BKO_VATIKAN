import json
import sys

# Force stdout to utf-8 to prevent emoji crash on Windows terminals
sys.stdout.reconfigure(encoding='utf-8')
with open('url.txt', 'r', encoding='utf-8') as f:
    url = f.read().strip()
username = url.rstrip('/').split('@')[-1].split('?')[0]

posts = []
with open(f'{username}/yt_dlp_out.json', 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        try:
            line = line.strip()
            if line:
                posts.append(json.loads(line))
        except Exception as e:
            pass

print(f"Total posts extracted via yt-dlp: {len(posts)}")

results = []
for p in posts:
    # yt-dlp truncates 'title', but 'description' has the full text
    full_desc = p.get('description')
    if full_desc:
        title = full_desc.replace('\n', ' ').strip()
    else:
        title = p.get('title', 'No Title')
        
    url = p.get('webpage_url', 'No URL')
    views = p.get('view_count', 0)
    likes = p.get('like_count', 0)
    comments = p.get('comment_count', 0)
    
    # Store for formatting
    results.append({
        "Title": title,
        "URL": url,
        "Views": views,
        "Likes": likes,
        "Comments": comments
    })
    print(f"Title: {title} | Views: {views} | Likes: {likes} | Comments: {comments}")

with open(f'{username}/tiktok_posts_summary.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2)
