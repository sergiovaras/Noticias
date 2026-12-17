import urllib.request
import xml.etree.ElementTree as ET
import json
from datetime import datetime

# Diccionario de canales de noticias en YouTube y su Channel ID
CANALES = {
     "TN - Todo Noticias": "UCj6PcyLvpnIRT_2W_mwa9Aw",
     "Canal RCN Noticias": "UCnr6pbeXJmkNQJ9PSYle7QQ",
     "Crónica TV": "UCT7KFGv6s2a-rh2Jq8ZdM1g",
     "CNN en Español": "UC_lEiu6917IJz03TnntWUaQ",
     "Canal Caracol Noticias": "UC2Xq2PK-got3Rtz9ZJ32hLQ",
     "TELEFE Noticias":"UChxGASjdNEYHhVKpl667Huw",
}

NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/"
}

def obtener_ultimos_videos(max_por_canal=3):
    videos_totales = []

    for medio, channel_id in CANALES.items():
        url = f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as response:
                xml_data = response.read()

            root = ET.fromstring(xml_data)
            entries = root.findall("atom:entry", NS)[:max_por_canal]

            for entry in entries:
                video_id = entry.find("yt:videoId", NS).text
                titulo = entry.find("atom:title", NS).text
                publicado = entry.find("atom:published", NS).text

                videos_totales.append({
                    "id": video_id,
                    "titulo": titulo,
                    "medio": medio,
                    "fecha": publicado,
                    "miniatura": f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
                })
        except Exception as e:
            print(f"Error al leer feed de {medio}: {e}")

    # Ordenar todos los videos del más reciente al más antiguo
    videos_totales.sort(key=lambda x: x["fecha"], reverse=True)

    with open("videos.json", "w", encoding="utf-8") as f:
        json.dump(videos_totales, f, ensure_ascii=False, indent=2)

    print(f"Se guardaron {len(videos_totales)} videos en videos.json")

if __name__ == "__main__":
    obtener_ultimos_videos()
