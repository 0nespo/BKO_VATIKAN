import json
from datetime import datetime
import os
import re
from collections import Counter

with open('url.txt', 'r', encoding='utf-8') as f:
    target_url = f.read().strip()
    
# Extract username from url (e.g., https://www.tiktok.com/@narasinusantara1 -> narasinusantara1)
username = target_url.rstrip('/').split('@')[-1].split('?')[0]

try:
    with open(f"{username}/tiktok_dump.json", "r", encoding="utf-8") as f:
        dump_data = json.load(f)
        user_info = dump_data.get('__DEFAULT_SCOPE__', {}).get('webapp.user-detail', {}).get('userInfo', {})
        user_module = user_info.get('user', {})
        stats = user_info.get('stats', {})
except Exception as e:
    print(f"Error loading tiktok_dump.json: {e}")
    user_module = {}
    stats = {}

try:
    with open(f"{username}/tiktok_posts_summary.json", "r", encoding="utf-8") as f:
        posts = json.load(f)
except Exception as e:
    print(f"Error loading tiktok_posts_summary.json: {e}")
    posts = []

current_date = datetime.now().strftime("%Y-%m-%d")

user_id = user_module.get('id', 'N/A')
nickname = user_module.get('nickname', 'N/A')
bio = user_module.get('signature', 'No bio yet')
followers = stats.get('followerCount', 'N/A')
following = stats.get('followingCount', 'N/A')
likes = stats.get('heartCount', 'N/A')
friend_count = stats.get('friendCount', 'N/A')
region = user_module.get('region', 'N/A')

create_time = user_module.get('createTime')
if create_time:
    account_created = datetime.fromtimestamp(int(create_time)).strftime('%Y-%m-%d %H:%M:%S')
else:
    account_created = "N/A"

output = f"""TikTok Profile Scraping Report
Generated on: {current_date}

Account Profile: @{username}
URL: {target_url}

--- PROFILE OVERVIEW ---
Username: {username}
Nickname: {nickname}
User ID: {user_id}
Followers: {followers}
Following: {following}
Likes: {likes}
Biography: {bio}
Account Created: {account_created}

--- ALL POSTS DATA ---
"""

all_hashtags = []
for i, p in enumerate(posts, 1):
    title = p.get('Title', 'No Title')
    
    # Extract hashtags (original case for display)
    tags_original = re.findall(r'#\w+', title)
    
    # Extract lowercase for the frequency counter
    tags_lower = [t.lower() for t in tags_original]
    all_hashtags.extend(tags_lower)
    
    # Clean title by removing hashtags
    title_clean = re.sub(r'#\w+', '', title).strip()
    
    output += f"{i}. {title_clean}\n"
    if tags_original:
        output += f"   {' '.join(tags_original)}\n"
    output += f"   URL: {p.get('URL', 'No URL')}\n"
    output += f"   Views: {p.get('Views', 0)} | Likes: {p.get('Likes', 0)} | Comments: {p.get('Comments', 0)}\n\n"

output += "--- HASTAG YANG SERING MUNCUL---\n"
hashtag_counts = Counter(all_hashtags)
if hashtag_counts:
    for i, (tag, count) in enumerate(hashtag_counts.most_common(), 1):
        output += f"{i}. {tag} ({count} kali)\n"
else:
    output += "Tidak ada hastag ditemukan.\n"
output += "\n"

from API_Prompt import generate_anteseden, generate_kegiatan, generate_analisis, generate_kesimpulan

top_hashtags_str = ', '.join([tag for tag, count in hashtag_counts.most_common(10)])

anteseden_ai = generate_anteseden(
    username=username,
    nickname=nickname,
    bio=bio,
    followers=followers,
    following=following,
    likes=likes,
    account_created=account_created,
    top_hashtags=top_hashtags_str,
    posts=posts,
    friend_count=friend_count,
    region=region
)

anteseden = f"--- ANTESEDEN ---\n{anteseden_ai}\n"
output += anteseden + "\n"

kegiatan_ai = generate_kegiatan(
    username=username,
    nickname=nickname,
    bio=bio,
    account_created=account_created,
    posts=posts
)

kegiatan = f"--- KEGIATAN ---\n{kegiatan_ai}\n"
output += kegiatan + "\n"

analisis_ai = generate_analisis(
    username=username,
    nickname=nickname,
    bio=bio,
    posts=posts
)

analisis = f"--- ANALISIS ---\n{analisis_ai}\n"
output += analisis + "\n"

kesimpulan_ai = generate_kesimpulan(
    username=username,
    nickname=nickname,
    bio=bio,
    account_created=account_created,
    posts=posts
)

kesimpulan = f"--- KESIMPULAN ---\n{kesimpulan_ai}\n"
output += kesimpulan + "\n"


output_filename = f"{username}/tiktok_data.txt"
os.makedirs(username, exist_ok=True)
with open(output_filename, "w", encoding="utf-8") as f:
    f.write(output)

print(f"Updated {output_filename}")
