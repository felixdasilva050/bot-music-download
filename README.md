# YouTube Music Downloader (320kbps) 🎵

Este projeto é um script automatizado em Python para baixar áudios do YouTube em alta qualidade (MP3 320kbps). Ele foi projetado para processar listas de links a partir de um arquivo de texto, ignorando playlists indesejadas e organizando tudo em pastas específicas.

## ✨ Funcionalidades
- **Alta Fidelidade:** Converte áudios automaticamente para MP3 em 320kbps.
- **Processamento em Lote:** Lê múltiplos links de um arquivo `links.txt`.
- **Limpeza de URLs:** Remove parâmetros de playlists (`&list=`) para baixar apenas o vídeo individual.
- **Interface Visual:** Inclui progresso em tempo real no terminal.
- **Organização Inteligente:** Utiliza a biblioteca `pathlib` para gerenciar pastas de forma segura.
- **Pós processamento:** Após baixar e converter, você poderá acessar em */musicas/nome_da_pasta_destino*

## 🚀 Pré-requisitos

### 1. Python
Certifique-se de ter o Python 3.7 ou superior instalado.

### 2. FFmpeg (Obrigatório)
O script utiliza o FFmpeg para a conversão de áudio. 
- Baixe em: [ffmpeg.org](https://ffmpeg.org/download.html)
- No código atual, o script busca o executável em: `C:\ffmpeg\bin`. 
- *Caso o seu esteja em outro local, altere a linha `ffmpeg_location` no script.*

### 3. Dependências Python
Instale a biblioteca necessária via terminal:
```bash
pip install -r requirements.txt
```
### 4. Qualquer IDE python (caso precise alterar algo)

## Como usar?
1. Crie um arquivo **_links.txt_** e coloque as URLs que deseja baixar
2. Se você não alterar o nome da pasta destino, dentro do código, as músicas serão baixadas na pasta */musicas* 
3. bastar chamar o script **main.py** com o python 
    ```bash
    python main.py
    ``` 