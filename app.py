from flask import Flask, render_template, request
import lyricsgenius

app = Flask(__name__)

genius = lyricsgenius.Genius("jB9s25IJlwZctAci-r7zSINgxPn-SpNPT4A0o5F9gel8z875bGQwl9zksz9kkk64")

@app.route("/", methods=["GET", "POST"])
def home():
    letra = None
    capa = None
    
    # 1. PEGAR OS DADOS DA URL (request.args)
    # Antes você usava request.form["musica"], agora use:
    musica = request.args.get("musica")
    artista = request.args.get("artista")

    # 2. SÓ FAZ A BUSCA SE TIVER ALGO ESCRITO
    if musica and artista:
        resultado = genius.search_song(musica, artista)
        
        if resultado:
            letra = resultado.lyrics
            capa = resultado.song_art_image_url
        else:
            letra = "ERRO_NOT_FOUND"
            capa = None


        resultado = genius.search_song(musica, artista)

        if resultado:
            letra = resultado.lyrics
            capa = resultado.song_art_image_url  # 👈 capa do álbum
        else:
            letra = "Música não encontrada."

    return render_template("buscador.html", letra=letra, capa=capa)

app.run(debug=True)