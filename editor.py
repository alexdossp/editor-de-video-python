from moviepy import VideoFileClip
from rich import print

# 1. DEFINIÇÃO DA FUNÇÃO
def cortar_video(arquivo_entrada, inicio_corte, fim_corte, arquivo_saida):
    print(f"Carregando o vídeo: {arquivo_entrada}...")
    clipe = VideoFileClip(arquivo_entrada)
    
    print(f"Cortando o trecho de {inicio_corte}s a {fim_corte}s...")
    trecho = clipe.subclipped(inicio_corte, fim_corte)
    
    print(f"Salvando o novo clipe como: {arquivo_saida}...")
    trecho.write_videofile(arquivo_saida, codec="libx264")
    print("[bold green]-- Processo concluído! --[/bold green]")
    

# 2. INTERFACE COM O UTILIZADOR
print("[bold green]-- Bem-vindo ao Editor de Vídeo --[/bold green]")
arquivo_entrada_usr = input("Digite o nome do arquivo de vídeo (ex: video/meu_video.mp4): ")
inicio_usr_str = input("Digite o tempo de início do corte (em segundos): ")
fim_usr_str = input("Digite o tempo de fim do corte (em segundos): ")
arquivo_saida_usr = input("Digite o nome para o novo arquivo (ex: meu_corte.mp4): ")

# Converter os tempos para números
inicio_usr = int(inicio_usr_str)
fim_usr = int(fim_usr_str)

# 3. CHAMADA DA FUNÇÃO COM OS DADOS DO UTILIZADOR
cortar_video(arquivo_entrada_usr, inicio_usr, fim_usr, arquivo_saida_usr)