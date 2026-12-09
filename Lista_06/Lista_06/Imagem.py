from PIL import Image, UnidentifiedImageError
import os

class Imagem:
    def __init__(self, caminho:str, filtro = None):
        '''Construtor que faz as verificações iniciais da imagem'''
        try:
            self.imagem = Image.open(caminho)
        except FileNotFoundError:
            raise FileNotFoundError("ERRO: Esse arquivo não existe ou foi colocado em outro diretório")
        
        except UnidentifiedImageError:
            raise UnidentifiedImageError("ERRO: Esse arquivo não é uma imagem")

        except (IsADirectoryError, PermissionError):
            raise OSError('ERRO: O caminho informado ou é uma pasta, ou não tem permissão de acesso')
        
        self.TIPO_IMAGEM = self.imagem.format

        if self.TIPO_IMAGEM not in ("PNG", "JPEG"):
            self.imagem.close()
            raise ValueError("ERRO: Esse arquivo não é um '.png' ou '.jpg | .jpeg'")

        nome_base, extensao = os.path.splitext(os.path.basename(caminho))
        if filtro:
            self.nome_imagem = f"{nome_base}_{filtro.lstrip('_')}{extensao}"
        else:
            self.nome_imagem = f"{nome_base}{extensao}"

    def abrir_imagem(self):
        '''Abre a imagem'''
        self.imagem.show()

    def salvar(self):
        '''Salva a imagem na pasta imagens_com_filtro sem sobrescrever'''
        try:
            os.makedirs("imagens_com_filtro", exist_ok=True)

            nome_base, extensao = os.path.splitext(self.nome_imagem)
            caminho_salvar = os.path.join("imagens_com_filtro", self.nome_imagem)

            contador = 1
            while os.path.exists(caminho_salvar):
                novo_nome = f"{nome_base}_{contador}{extensao}"
                caminho_salvar = os.path.join("imagens_com_filtro", novo_nome)
                contador += 1

            if extensao.lower() in (".jpg", ".jpeg") and self.imagem.mode != "RGB":
                self.imagem = self.imagem.convert("RGB")
                
            self.imagem.save(caminho_salvar)
            return caminho_salvar
        
        except PermissionError:
            raise PermissionError("ERRO: Sem permissão para salvar a imagem")

        except ValueError:
            raise ValueError("ERRO: Extensão ou formato de arquivo inválido")

        except OSError as erro:
            raise OSError(f"ERRO: Não foi possível salvar a imagem no disco ({erro})")