from pathlib import Path
from urllib.parse import urlparse, unquote

from Download import Download
from Imagem import Imagem


class DownloadURL(Download):
    
    PASTA = "imagens" 
    EXTENSOES = (".jpg", ".jpeg", ".png")

    def eh_url_imagem(self, url: str) -> bool:
        return Path(urlparse(url).path).suffix.lower() in self.EXTENSOES

    def baixar(self, url: str) -> tuple[Imagem | None, str | None]:
        '''Retorna (imagem, caminho) ou (None, None) se algo der errado'''
        try:
            sucesso, conteudo = self.download_imagem(url)
            if not sucesso:
                return None, None

            caminho = self._salvar(url, conteudo)

            try:
                return Imagem(str(caminho)), str(caminho)
            except (OSError, ValueError):
                caminho.unlink()  # apaga o arquivo que não é uma imagem válida
                raise

        except (OSError, ValueError) as erro:
            print(f"ERRO: {str(erro).removeprefix('ERRO: ')}")
            return None, None

    def _salvar(self, url: str, conteudo: bytes) -> Path:
        '''Grava os bytes em disco sem sobrescrever arquivos existentes'''
        nome = Path(unquote(urlparse(url).path)).name

        pasta = Path(self.PASTA)
        pasta.mkdir(parents=True, exist_ok=True)

        caminho = pasta / nome
        contador = 1
        while caminho.exists():
            caminho = pasta / f"{Path(nome).stem}_{contador}{Path(nome).suffix}"
            contador += 1

        caminho.write_bytes(conteudo)
        return caminho