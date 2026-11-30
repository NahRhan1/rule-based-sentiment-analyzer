import re
from collections import Counter 

Kata_positif = ['bagus', 'baik', 'luar biasa', 'hebat', 'menyenangkan', 'indah', 'sangat baik', 'positif', 'mantap', 'terbaik']
Kata_negatif = ['buruk', 'jelek', 'menyedihkan', 'mengecewakan', 'tidak baik', 'negatif', 'parah', 'sangat buruk', 'terburuk', 'menakutkan']
stopwords = ['yang', 'dan', 'di', 'ke', 'dari', 'untuk', 'dengan', 'pada', 'adalah', 'ini', 'itu', 'saya', 'kamu', 'mereka', 'kami', 'anda']

def analisis_teks(teks: str):
    kata_bersih = re.findall(r'\b[a-z]+\b', teks.lower())

    skor_pos = sum(1 for k in kata_bersih if k in Kata_positif)
    skor_neg = sum(1 for k in kata_bersih if k in Kata_negatif)

    if skor_pos > skor_neg:
        sentimen = 'Positif'
    elif skor_neg > skor_pos:
        sentimen = 'Negatif'
    else:
        sentimen = 'Netral'

    kata_penting = [k for k in kata_bersih if k not in stopwords]
    top_keywords = Counter(kata_penting).most_common(3)

    return {
        'total_kata': len(kata_bersih),
        'sentimen': sentimen,
        'skor': f"+{skor_pos} / -{skor_neg}",
        'kata_kunci_teratas': top_keywords
    }

if __name__ == "__main__":
    contoh_ulasan = (
        "Dimsum ini rasanya enak banget dan harganya murah. "
        "Pelayanan penjual sangat ramah, meskipun antrean agak lama tapi tetap puas!"
    )
    hasil = analisis_teks(contoh_ulasan)
    print("Hasil Analisis Teks:")
    for kunci, nilai in hasil.items():
        print(f"{kunci}: {nilai}")