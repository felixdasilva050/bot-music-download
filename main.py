import yt_dlp
import os
import sys
from pathlib import Path


def progresso_hook(d):
    """Exibe o progresso do download no terminal"""
    if d['status'] == 'downloading':
        p = d.get('_percent_str', '0%')
        v = d.get('_speed_str', 'N/A')
        eta = d.get('_eta_str', 'N/A')
        sys.stdout.write(f"\r[Download] {p} | Vel: {v} | Resta: {eta}   ")
        sys.stdout.flush()

    if d['status'] == 'finished':
        print("\n[✔] Download concluído! Convertendo para MP3 320kbps via FFmpeg...")


def baixar_musica_limpa(url_bruta, pasta_destino):
    base = Path("musicas")
    if str(pasta_destino).lower() != 'nome_da_pasta_destino':
        pasta_destino = base / pasta_destino
    else:
        pasta_destino = base

    # Se o link tiver &list=, pegamos apenas o que vem antes (o vídeo)
    if "&list=" in url_bruta:
        url = url_bruta.split("&list=")[0]
    else:
        url = url_bruta

    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    opcoes = {
        'format': 'bestaudio/best',
        'ffmpeg_location': "C:\\ffmpeg\\bin", #caso esteja em outro local altere aqui.
        'source_address': '0.0.0.0',
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'outtmpl': f'{pasta_destino}/%(title)s.%(ext)s',
        'restrictfilenames': True,
        'noplaylist': True,  # Força a ignorar a lista
        'progress_hooks': [progresso_hook],
        'quiet': False,  # Deixamos visível ver o progresso inicial e não pensarmos que travou
    }

    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            print(f"\n--- Processando vídeo: {url} ---")
            ydl.download([url])
            print(f"✨ Concluído! Verifique a pasta '{pasta_destino}'.\n")
    except Exception as e:
        print(f"\n Erro: {e}")


if __name__ == "__main__":
    # arquivo txt com as url
    ARQUIVO_LINKS = "links.txt"

    if os.path.exists(ARQUIVO_LINKS):
        with open(ARQUIVO_LINKS, "r", encoding="utf-8") as f:
            links = [linha.strip() for linha in f.readlines() if linha.strip()]

        total = len(links)
        print(f"=== Encontrados {total} links no arquivo {ARQUIVO_LINKS} ===")

        for i, link in enumerate(links, 1):
            print(f"\n({i}/{total}) Iniciando...")
            baixar_musica_limpa(link, 'nome_da_pasta_destino')

        print("\n==============================================")
        print("PROCESSO DE LISTA CONCLUÍDO!")
        print("==============================================")
    else:
        print(f"Erro: O arquivo '{ARQUIVO_LINKS}' não foi encontrado na pasta.")