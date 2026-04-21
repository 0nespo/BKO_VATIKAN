from openai import OpenAI
from datetime import datetime
import re

def get_date_strings(account_created):
    months = {
        "01": "Januari", "02": "Februari", "03": "Maret", "04": "April",
        "05": "Mei", "06": "Juni", "07": "Juli", "08": "Agustus",
        "09": "September", "10": "Oktober", "11": "November", "12": "Desember"
    }
    try:
        if account_created != "N/A":
            dt = datetime.strptime(account_created, '%Y-%m-%d %H:%M:%S')
            created_month = f"{months[dt.strftime('%m')]} {dt.year}"
            created_full = f"{dt.day} {months[dt.strftime('%m')]} {dt.year} pukul {dt.strftime('%H.%M.%S')} WIB"
            created_para = f"{dt.day} {months[dt.strftime('%m')]} {dt.year} ({dt.strftime('%H:%M:%S')})"
        else:
            created_month = "N/A"
            created_full = "N/A"
            created_para = "N/A"
    except:
        created_month = "N/A"
        created_full = account_created
        created_para = account_created
    return created_month, created_full, created_para

def format_num(n):
    try:
        return f"{int(n):,}".replace(",", ".")
    except:
        return str(n)

def generate_anteseden(username, nickname, bio, followers, following, likes, account_created, top_hashtags, posts, friend_count='N/A', region='N/A'):
    print(f"Generating ANTESEDEN via NVIDIA API for {username}...")

    prompt = f"""Tolong buatkan teks analisis intelijen (Anteseden) berdasarkan data scraping aktual dari akun TikTok @{username}. Anda HARUS menganalisis dari data yang diberikan di bawah ini.

DATA PROFIL:
Username: {username}
Nickname: {nickname}
Bio: {bio}
Followers: {followers}
Following: {following}
Likes: {likes}
Total Video (tersedia): {len(posts)}
Top Hashtags: {top_hashtags}

DATA POSTINGAN (Berdasarkan urutan dari yang terbaru ke terlama):
"""
    for p in posts[:20]:
        prompt += f"- {p.get('Title', 'No Title')} (Views: {p.get('Views', 0)}, Likes: {p.get('Likes', 0)})\n"

    prompt += f"""
Buatlah narasi analisis yang SPESIFIK, mendalam dan komprehensif berdasarkan data di atas.

Aturan SANGAT KETAT:
- Analisis Anda HARUS mencerminkan data aktual di atas. Rangkumlah isu spesifik, sentimen, pergeseran topik, dan tujuan narasi dari akun tersebut.
- Masing-masing poin HARUS bernomor (1., 2., 3., dst.) berurutan. Buat sekitar 5 hingga 8 poin.
- Poin 1 HARUS membahas fokus aktivitas sejak awal pembentukannya.
- Poin 2 HARUS membahas konten awal yang dipublikasikan dan apa indikasinya.
- Poin 3 dan seterusnya HARUS membahas konsistensi postingan, sentimen terhadap tokoh/institusi tertentu (Sebutkan secara spesifik jika ada di data, misal TNI, Polri, Pemerintah, Presiden, dsb), serta pergeseran fokus konten.
- Poin Terakhir HARUS berupa kesimpulan. Awali dengan: "Secara keseluruhan, sejak..."
- Gunakan bahasa formal intelijen dan ikuti GAYA BAHASA, STRUKTUR KALIMAT, dan KOSAKATA persis seperti contoh di bawah ini (misalnya menggunakan frasa "Hal ini mengindikasikan bahwa...", "Pola ini menunjukkan...", "Secara umum, aktivitas tersebut mencerminkan...", "dengan kecenderungan pengambilan potongan informasi...").
- JANGAN gunakan format markdown bold/bintang ganda (**) sama sekali.
- JANGAN berikan teks pembuka atau penutup (langsung mulai dengan nomor 1).
- WAJIB sertakan baris baru di bawah SETIAP poin (jika relevan dengan konten) yang menyebutkan referensinya. Format HARUS persis: "Referensi : video id : [ID 1], video id : [ID 2]".

CONTOH GAYA PENULISAN YANG DIHARAPKAN (Ini HANYA contoh format gaya penulisan, isinya HARUS disesuaikan dengan data profil dan postingan @{username} di atas):
1. Berdasarkan hasil penelusuran awal, sejak awal pembentukannya, akun menunjukkan aktivitas yang berfokus pada isu-isu sosial dan politik dalam negeri.
2. Konten awal yang dipublikasikan berkaitan dengan aksi demonstrasi yang mengangkat tuntutan penangkapan dan pemeriksaan terhadap tokoh tertentu, khususnya terkait isu spesifik. Hal ini mengindikasikan bahwa sejak awal, akun telah terlibat dalam penyebaran isu-isu sensitif yang berpotensi mempengaruhi opini publik.
Referensi : video id : 7620769864512261396
3. Selanjutnya, akun secara konsisten memposting berbagai konten terkait dinamika politik yang terjadi di Indonesia, serta narasi yang cenderung menyoroti institusi TNI dalam konteks negatif, termasuk indikasi penyebaran disinformasi. Pola ini menunjukkan adanya kecenderungan dalam membangun framing tertentu terhadap institusi tersebut.
Referensi : video id : 7620754899378244885, video id : 7620769864512261396
4. Di sisi lain, akun juga teridentifikasi mempublikasikan konten yang bersifat positif terhadap institusi lain, sehingga menunjukkan adanya perbedaan kecenderungan narasi yang dibangun terhadap aparat negara. Secara umum, aktivitas tersebut mencerminkan adanya pola komunikasi yang berpotensi membentuk persepsi publik secara selektif terhadap isu dan institusi tertentu.
5. Selanjutnya, akun juga memposting konten terkait kasus viral yang menampilkan dugaan tindakan aparatur dalam situasi konflik, namun sumber dan konteks video tidak dapat dipastikan secara utuh. Terdapat pula konten yang membandingkan kebijakan yang menunjukkan adanya kecenderungan narasi tertentu.
6. Secara keseluruhan, sejak awal akun menunjukkan pergeseran fokus konten ke isu-isu sensitif terkait keamanan, dengan kecenderungan pengambilan potongan informasi yang tidak utuh serta narasi yang berulang pada isu serupa.
"""

    try:
        client = OpenAI(
          base_url = "https://integrate.api.nvidia.com/v1",
          api_key = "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"
        )

        completion = client.chat.completions.create(
          model="openai/gpt-oss-120b",
          messages=[{"role":"user","content":prompt}],
          temperature=0.7,
          top_p=1,
          max_tokens=2048,
        )
        anteseden_ai = completion.choices[0].message.content.strip()
        anteseden_ai = anteseden_ai.replace('**', '')
    except Exception as e:
        anteseden_ai = f"1. (Gagal generate API: {e})"

    created_month, created_full, created_para = get_date_strings(account_created)

    region_str = region if region != 'N/A' and region else 'tidak diketahui'
    intro_paragraph = (
        f"1. Berdasarkan hasil penelusuran, akun @{username} dibuat pada tanggal {created_para} "
        f"dengan wilayah operasional terkunci di {region_str}. Akun berstatus publik dan tidak pernah "
        f"mengalami perubahan username sejak dibuat. Akun ini tidak menampilkan identitas personal yang jelas, "
        f"sehingga bersifat anonim tanpa informasi pendukung seperti nama asli, email, atau keterangan identitas "
        f"lainnya. Dari sisi statistik, akun memiliki {format_num(followers)} followers, {format_num(following)} following, "
        f"{format_num(likes)} total likes (hearts), {format_num(len(posts))} video, serta {format_num(friend_count)} friends."
    )
    
    # Adjust numbering of the AI response to start from 2
    anteseden_ai_adjusted = ""
    lines = anteseden_ai.split('\n')
    for idx, line in enumerate(lines, 2):
        # replace the leading number with the new one
        line = re.sub(r'^\d+\.', f'{idx}.', line)
        anteseden_ai_adjusted += line + "\n"

    final_anteseden = f"{intro_paragraph}\n{anteseden_ai_adjusted.strip()}\n"

    return final_anteseden.strip()


def generate_analisis(username, nickname, bio, posts):
    print(f"Generating ANALISIS via NVIDIA API for {username}...")

    prompt = f"""Tolong buatkan teks analisis intelijen berdasarkan data scraping aktual dari akun TikTok @{username}. Anda HARUS menganalisis dari data yang diberikan di bawah ini.

Bio: {bio}
Postingan Terakhir (Judul, Views, Likes):
"""
    for p in posts[:15]:
        url = p.get('URL', '')
        video_id = url.rstrip('/').split('/')[-1] if url else 'No ID'
        prompt += f"- [Video ID: {video_id}] {p.get('Title', 'No Title')} (Views: {p.get('Views', 0)}, Likes: {p.get('Likes', 0)})\n"

    prompt += f"""
Buatlah narasi analisis yang mendalam dan komprehensif, terdiri dari 3 hingga 5 poin, tergantung pada informasi berharga yang bisa diekstrak dari dataset di atas.

Aturan SANGAT KETAT:
- Analisis Anda HARUS mencerminkan data aktual dari Bio, Judul Postingan, dan Hashtag di atas. Rangkumlah isu, sentimen, dan tujuan dari dataset tersebut.
- Masing-masing poin HARUS bernomor (1., 2., 3., dst.) berurutan.
- JANGAN gunakan awalan berulang seperti "Ditemukan bahwa..." di setiap poin.
- PENTING: JANGAN berikan teks pembuka atau penutup. Langsung mulai dengan nomor 1.
- Ikuti GAYA BAHASA intelijen, KOSAKATA, dan STRUKTUR KALIMAT persis seperti contoh di bawah ini.
- WAJIB sertakan baris baru di bawah SETIAP poin (jika relevan dengan konten) yang menyebutkan referensinya. Format HARUS persis: "Referensi : video id : [ID 1], video id : [ID 2]".

CONTOH GAYA PENULISAN (Isinya HANYA contoh, Anda WAJIB menyesuaikan analisis dengan data asli akun @{username} di atas):
1. Akun @{username} menunjukkan pergeseran konten dari tema umum menuju isu sosial-politik sejak awal. Setelah periode tertentu, konten lebih dominan mengangkat isu yang berkaitan dengan [sebutkan Tokoh/Institusi jika ada] dalam konteks negatif. Banyak unggahan berupa potongan video pendek yang tidak disertai konteks penuh, sehingga berpotensi menimbulkan bias interpretasi.
Referensi : video id : 7620769864512261396
2. Terdapat pola berulang dalam penyajian konten yang menyoroti dugaan pelanggaran atau kasus yang melibatkan oknum tertentu. Penggunaan potongan video tanpa konteks lengkap mengindikasikan potensi selective content framing. Narasi yang dibangun cenderung memperkuat persepsi negatif secara konsisten, sehingga dapat dikategorikan sebagai kecenderungan negative framing atau farming isu negatif.
Referensi : video id : 7620754899378244885, video id : 7620769864512261396
3. Narasi terhadap pihak tertentu cenderung kritis dan berulang pada isu yang bersifat sensitif. Di sisi lain, terdapat konten yang mengarah pada apresiasi terhadap pihak lain, yang menunjukkan adanya perbedaan kecenderungan framing. Hal ini mengindikasikan adanya bias dalam penyajian perspektif.
4. Berdasarkan bio dan hashtag, terdapat indikasi keterhubungan dengan akun/isu lain yang diketahui mengangkat isu reformasi dan kritik terhadap institusi pemerintahan. Terdapat pola yang sama dengan akun yang berfokus pada penyebaran sentimen serupa.
"""

    try:
        client = OpenAI(
          base_url = "https://integrate.api.nvidia.com/v1",
          api_key = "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"
        )

        completion = client.chat.completions.create(
          model="openai/gpt-oss-120b",
          messages=[{"role":"user","content":prompt}],
          temperature=0.7,
          top_p=1,
          max_tokens=2048,
        )
        analisis_ai = completion.choices[0].message.content.strip()
        analisis_ai = analisis_ai.replace('**', '')
    except Exception as e:
        analisis_ai = f"1. (Gagal generate API: {e})"

    return analisis_ai.strip()


def generate_kegiatan(username, nickname, bio, account_created, posts):
    print(f"Generating KEGIATAN via NVIDIA API for {username}...")
    created_month, _, _ = get_date_strings(account_created)
    
    prompt = f"""Tolong buatkan teks laporan intelijen bagian "KEGIATAN" (Profiling Akun) berdasarkan data scraping aktual dari akun TikTok @{username}.

Nickname: {nickname}
Bio: {bio}
Bulan Aktif: {created_month}
Postingan Terakhir (Judul, Views, Likes):
"""
    for p in posts[:15]:
        url = p.get('URL', '')
        video_id = url.rstrip('/').split('/')[-1] if url else 'No ID'
        prompt += f"- [Video ID: {video_id}] {p.get('Title', 'No Title')} (Views: {p.get('Views', 0)}, Likes: {p.get('Likes', 0)})\n"

    prompt += f"""
Aturan SANGAT KETAT:
- Awali teks dengan kalimat pembuka: "Berdasarkan hasil profiling awal, pengguna yang mengendalikan akun @{username} terindikasi beroperasi secara [anonim/pseudonim/pribadi/institusi], berikut hasilnya;" (pilih salah satu sesuai analisis Anda).
- Buat daftar berpoin menggunakan huruf alfabet (a., b., c., d., e., f., g., dst.).
- Poin a: Analisis penggunaan identitas (apakah nama asli atau pseudonim/portal) berdasarkan Nickname "{nickname}" dan Bio.
- Poin b: Tema utama yang sengaja diangkat oleh akun ini (ambil dari analisis judul postingan).
- Poin c: Analisis susunan profil, apakah menonjolkan fitur personal atau hanya berfungsi sebagai corong penyebaran narasi.
- Poin d: Analisis mayoritas interaksi dan sebaran views (apakah organik, ada lonjakan viral, atau indikasi terkoordinasi/simpatisan anonim).
- Poin e: Apakah terdapat tautan silang ke akun sosmed lain di bio? (Analisis Bio: "{bio}").
- Poin f: HARUS BERBUNYI PERSIS SEPERTI INI: "Pada riwayat akun tercatat bahwa aktivitas pergerakannya mulai dieksekusi secara intensif sejak bulan {created_month}."
- Poin g: Kesimpulan dugaan afiliasi pengelola akun (misal: OPOSISI, Aktivis Radikal, Simpatisan, Entitas Pro-Pemerintah, dsb) dan sikapnya terhadap institusi atau figur pemerintahan.
- JANGAN gunakan format markdown bold/bintang ganda (**) sama sekali. Gunakan tanda kutip ("...") untuk penekanan frasa penting.
- Jangan tambahkan teks penutup apapun di akhir.
- WAJIB sertakan baris baru di bawah SETIAP poin (jika relevan dengan konten video tertentu) yang menyebutkan referensinya. Format HARUS persis: "Referensi : video id : [ID 1], video id : [ID 2]".

CONTOH PENGGUNAAN REFERENSI (HANYA CONTOH):
a. Tema utama yang sengaja diangkat oleh akun ini berkaitan dengan aksi provokasi massal.
Referensi : video id : 7620769864512261396, video id : 7620754899378244885
"""

    try:
        client = OpenAI(
          base_url = "https://integrate.api.nvidia.com/v1",
          api_key = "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"
        )

        completion = client.chat.completions.create(
          model="openai/gpt-oss-120b",
          messages=[{"role":"user","content":prompt}],
          temperature=0.7,
          top_p=1,
          max_tokens=2048,
        )
        kegiatan_ai = completion.choices[0].message.content.strip()
        kegiatan_ai = kegiatan_ai.replace('**', '')
        return kegiatan_ai
    except Exception as e:
        return f"Berdasarkan hasil profiling awal... (Gagal generate API: {e})"


def generate_kesimpulan(username, nickname, bio, account_created, posts):
    print(f"Generating KESIMPULAN via NVIDIA API for {username}...")
    
    created_month, created_full, created_para = get_date_strings(account_created)
    year = created_full.split()[-1] if created_full != "N/A" else "beberapa waktu terakhir"
    
    prompt = f"""Tolong buatkan teks Kesimpulan analisis intelijen berdasarkan data scraping aktual dari akun TikTok @{username}. Anda HARUS menganalisis dari data yang diberikan di bawah ini.

Bio: {bio}
Tahun Pembuatan Akun: {year}
Postingan Terakhir (Judul, Views, Likes):
"""
    for p in posts[:15]:
        prompt += f"- {p.get('Title', 'No Title')} (Views: {p.get('Views', 0)}, Likes: {p.get('Likes', 0)})\n"

    prompt += f"""
Buatlah narasi KESIMPULAN yang padat, komprehensif, dan HARUS TEPAT TERDIRI DARI 3 PARAGRAF.

Aturan SANGAT KETAT:
- Analisis Anda HARUS mencerminkan data aktual dari Bio, Judul Postingan, dan Hashtag di atas.
- JANGAN gunakan format penomoran (1., 2., 3., dst) sama sekali. WAJIB TEPAT 3 PARAGRAF.
- Paragraf 1: Bahas profil umum, sejak kapan aktif, dan fokus utamanya (sesuai data judul/hashtag). Awali persis dengan "Berdasarkan hasil profiling dan analisa terhadap akun @{username}..."
- Paragraf 2: Bahas kecenderungan narasi akun tersebut, apakah mengangkat institusi/oknum tertentu secara berulang dalam konteks negatif (atau positif), serta penggunaan metode (misal potongan video).
- Paragraf 3: Bahas adanya ketidakseimbangan (bias/selective framing) jika ada, keterkaitan jaringan berdasarkan tagar/bio, dan status akun ini secara keseluruhan dalam penyebaran isu.
- JANGAN gunakan format markdown bold/bintang ganda (**) sama sekali.
- PENTING: JANGAN berikan teks pembuka atau penutup. Langsung berikan 3 paragraf tersebut.

CONTOH GAYA PENULISAN KESIMPULAN (Isinya HANYA contoh, Anda WAJIB menyesuaikan dengan data asli akun @{username} di atas, WAJIB 3 PARAGRAF):
Berdasarkan hasil profiling dan analisa terhadap akun @{username}, dapat disimpulkan bahwa akun merupakan akun publik yang aktif dalam jangka panjang dengan pergeseran fokus konten menuju isu sosial-politik sejak tahun tertentu.

Akun menunjukkan kecenderungan konsisten dalam mengangkat narasi yang menyoroti institusi tertentu dalam konteks negatif, dengan penggunaan konten berupa potongan video yang tidak selalu memiliki konteks lengkap. Hal ini mengindikasikan adanya pola selective framing yang berpotensi memperkuat persepsi negatif terhadap pihak tersebut secara berulang.

Di sisi lain, terdapat pula konten yang menunjukkan apresiasi terhadap institusi lain, yang memperkuat indikasi adanya ketidakseimbangan dalam penyajian narasi. Dari sisi jaringan, akun memiliki keterhubungan tidak langsung dengan akun yang juga membahas isu reformasi atau kritik. Secara umum, akun @{username} terindikasi sebagai akun yang berperan dalam amplifikasi isu-isu sensitif melalui pola penyajian konten yang berulang, namun tidak ditemukan bukti adanya koordinasi, afiliasi, atau pengendali eksternal yang dapat diverifikasi secara langsung.
"""

    try:
        client = OpenAI(
          base_url = "https://integrate.api.nvidia.com/v1",
          api_key = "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"
        )

        completion = client.chat.completions.create(
          model="openai/gpt-oss-120b",
          messages=[{"role":"user","content":prompt}],
          temperature=0.7,
          top_p=1,
          max_tokens=2048,
        )
        kesimpulan_ai = completion.choices[0].message.content.strip()
        kesimpulan_ai = kesimpulan_ai.replace('**', '')
    except Exception as e:
        kesimpulan_ai = f"Berdasarkan hasil profiling dan analisa terhadap akun @{username}, (Gagal generate API: {e})"

    return kesimpulan_ai.strip()
