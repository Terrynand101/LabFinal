from PIL.ImageFilter import BLUR
from PIL.ImageFilter import CONTOUR
from PIL.ImageOps import invert
from PIL import Image, ImageOps, ImageFilter

from Imagem import Imagem


class EscalaCinza:

    @staticmethod
    def escala_cinza(caminho: str) -> Imagem:

        try:
            imagem_escala_cinza = Imagem(caminho, filtro="escala_cinza")

            imagem_escala_cinza.imagem = imagem_escala_cinza.imagem.convert("L")

            imagem_escala_cinza.imagem.show() 

            return imagem_escala_cinza
        
        except Exception as erro:
            print(f" Erro ao aplicar o filtro: {erro}")
            return None

        

class PretoBranco:
    @staticmethod
    def preto_branco(caminho: str) -> Imagem:

        try:
            imagem_preto_branco = Imagem(caminho, filtro="preto_branco")

            imagem_preto_branco.imagem = imagem_preto_branco.imagem.convert("1")

            imagem_preto_branco.imagem.show() 

            return imagem_preto_branco
        
        except Exception as erro:
            print(f" Erro ao aplicar o filtro: {erro}")
            return None
    

class Cartoon:
    @staticmethod
    def cartoon(caminho: str) -> Imagem | None:
        try:
            img_cartoon = Imagem(caminho, filtro="cartoon")

            base_rgb = img_cartoon.imagem.convert("RGB")

            # 1. Reduz a paleta de cores para criar áreas mais uniformes
            posterizada = ImageOps.posterize(base_rgb, bits=3)

            # 2. Detecta bordas, converte em máscara escura e aplica sobre a imagem
            bordas = (
                base_rgb.convert("L")
                .filter(ImageFilter.FIND_EDGES)
                .point(lambda p: 255 if p < 70 else 0)
                .convert("RGB")
            )

            # Combina a imagem posterizada com as bordas escuras
            resultado = Image.blend(posterizada, bordas, alpha=0.35)

            # Se a imagem original tinha transparência (RGBA), preserva o canal alfa
            if img_cartoon.imagem.mode == "RGBA":
                _, _, _, alfa = img_cartoon.imagem.split()
                resultado = resultado.convert("RGBA")
                r, g, b, _ = resultado.split()
                resultado = Image.merge("RGBA", (r, g, b, alfa))



            img_cartoon.imagem = resultado
            img_cartoon.imagem.show()
            return img_cartoon
        except Exception as erro:
            print(f" Erro ao aplicar o filtro: {erro}")
            return None

class Negativo:
    @staticmethod
    def negativo(caminho: str) -> Imagem:

        try:
            imagem_negativo = Imagem(caminho, filtro="_negativo")

            if imagem_negativo.imagem.mode == "RGBA":
                r, g, b, alfa = imagem_negativo.imagem.split()
                rgb_invertido = invert(Image.merge("RGB", (r, g, b)))
                r_inv, g_inv, b_inv = rgb_invertido.split()
                imagem_negativo.imagem = Image.merge("RGBA", (r_inv, g_inv, b_inv, alfa))
            else:
                # Para imagens JPG ou RGB comuns, basta uma única linha:
                imagem_negativo.imagem = invert(imagem_negativo.imagem.convert("RGB"))

            imagem_negativo.imagem.show()

            return imagem_negativo
        
        except Exception as erro:
            print(f" Erro ao aplicar o filtro: {erro}")
            return None

class Contorno:
    @staticmethod
    def contorno(caminho: str) -> Imagem:
        try:
            imagem_contorno = Imagem(caminho, filtro="_contorno")

            imagem_contorno.imagem = imagem_contorno.imagem.filter(CONTOUR)
            
            imagem_contorno.imagem.show()

            return imagem_contorno
    
        except Exception as erro:
            print(f" Erro ao aplicar o filtro: {erro}")
            return None

class Blurred:

    @staticmethod
    def blurred(caminho: str) -> Imagem:
        try:
            imagem_borrada = Imagem(caminho, filtro="_blurred")

            imagem_borrada.imagem = imagem_borrada.imagem.filter(BLUR)
            
            imagem_borrada.imagem.show()

            return imagem_borrada

        except Exception as erro:
            print(f" Erro ao aplicar o filtro: {erro}")
            return None

# EscalaCinza.escala_cinza("imagens/pillow-logo.png")
# PretoBranco.preto_branco("imagens/pillow-logo.png")
# Negativo.negativo("imagens/pillow-logo.png")
# Contorno.contorno("imagens/pillow-logo.png")
# Blurred.blurred("imagens/pillow-logo.png")