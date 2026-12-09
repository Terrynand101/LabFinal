import requests
from pathlib import Path
from urllib.parse import urlparse, unquote

class Download:
    def __init__(self):

        self.TEMPO_ESPERA = 5
        self.TAMANHO_MAXIMO_IMAGEM = 10 * 1024 * 1024

    def eh_url_valido(self, url:str) -> bool:
        '''Verifica se a **`url`** é válida'''
        if not url :
            return False

        esquema_url = urlparse(url)

        tem_protocolo = esquema_url.scheme in ("https","http")
        tem_dominio = "." in esquema_url.netloc

        return tem_protocolo and tem_dominio

    def eh_url_imagem(self,url:str)->bool:
        '''Verifica se a utl fornecida direciona a uma imagem'''
        esquema_url = urlparse(url)

        if ".jpg" in esquema_url.path:
            return True
        
        if ".jpeg" in esquema_url.path:
            return True
        
        if ".png" in esquema_url.path:
            return True

        return False

    def download_imagem(self, url) -> tuple[bool, bytes]:
        '''Faz o download da imagem'''

        if not self.eh_url_valido(url):
            print(f"ERRO: A url {url} não é válida")
            return False,None

        if not self.eh_url_imagem(url):
            print(f"ERRO: A url {url} não é direciona a uma imagem.")
            return False,None

        try:
            # LENDO O CABEÇALHO DA IMAGEM:
            cabeca   = requests.head(url, timeout = self.TEMPO_ESPERA)
            tamanho = int(cabeca.headers.get("Content-Length", 0))


            if tamanho > self.TAMANHO_MAXIMO_IMAGEM:
                print(f"ERRO: Os tamanho baixado excede o tamanho de {self.TAMANHO_MAXIMO_IMAGEM}Mb")
                return False,None

            requisicao_imagem = requests.request("GET", url, stream=True, timeout = self.TEMPO_ESPERA)


            if requisicao_imagem.status_code != 200:
                print("ERRO: Não foi possível realizar a requisição. Tente novamente.")
                return False,None

            bytes_baixados = 0
            pacotes = []

            for chunks in requisicao_imagem.iter_content(chunk_size=8192):
                bytes_baixados += len(chunks)

                if bytes_baixados > self.TAMANHO_MAXIMO_IMAGEM:
                    print(f"ERRO: Os tamanho baixado excede o tamanho de {self.TAMANHO_MAXIMO_IMAGEM}Mb")
                    return False,None

                pacotes.append(chunks)

        except Exception as erro:
            print(f"ERRO: {erro}")
            return False,None


        return True, b"".join(pacotes)

    def salvar_imagem_diretorio(self, url, caminho = "imagens"):
        '''Baixa e salva a imagem no diretório'''

        path = urlparse(url).path

        nome_imagem = unquote(Path(path).name)

        resultado, imagem = self.download_imagem(url)

        if resultado == True:
            pasta = Path(caminho)
            pasta.mkdir(parents=True, exist_ok=True)

            with open(f"{caminho}/{nome_imagem}", "wb") as arquivo:
                arquivo.write(imagem)


#teste = Download()

#teste.salvar_imagem_diretorio("https://pillow.readthedocs.io/en/stable/_static/pillow-logo.png")