from pathlib import Path
from DownloadURL import DownloadURL
from Filtros import Blurred, Cartoon, Contorno, EscalaCinza, Negativo, PretoBranco
from PIL import Image
from Imagem import Imagem, UnidentifiedImageError
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import os
import time
import filecmp
import shutil


console = Console()


def limpar() -> None:
    '''Limpa o terminal'''
    os.system('cls' if os.name == 'nt' else 'clear')


class Menu:
    def __init__(self):
        self.titulo = 'Mini Editor de Imagens'
        self.imagem_obj = None
        self.caminho_atual = None
        self.downloader = DownloadURL()
        self.executando = True

    def mostrar_filtros(self):
        opcoes_filtros = (
            "[cyan]1[/cyan] - Escala de cinza\n"
            "[cyan]2[/cyan] - Preto e branco\n"
            "[cyan]3[/cyan] - Cartoon\n"
            "[cyan]4[/cyan] - Negativo\n"
            "[cyan]5[/cyan] - Contorno\n"
            "[cyan]6[/cyan] - Blurred\n"
            "[red]0[/red] - Voltar"
        )
        console.print(Panel(opcoes_filtros, title="Filtros Disponíveis", border_style="magenta"))

    def mostrar_opcoes(self):
        if self.imagem_obj:
            status = f"[green]Imagem atual:[/green] {self.caminho_atual}\n\n"
        else:
            status = "[yellow]Nenhuma imagem foi selecionada![/yellow]\n\n"

        opcoes = (
            status +
            "[cyan]1[/cyan] - Carregar imagem atual\n"
            "[cyan]2[/cyan] - Selecionar imagem do diretório\n"
            "[cyan]3[/cyan] - Baixar imagem da internet\n"
            "[cyan]4[/cyan] - Aplicar filtro\n"
            "[cyan]5[/cyan] - Listar imagens locais disponíveis\n"
            "[red]0[/red] - Sair"
        )
        console.print(Panel(opcoes, title=f"[bold]{self.titulo}[/bold]", border_style="blue"))

    def executar(self):
        opc: int

        while self.executando:
            self.mostrar_opcoes()
            try:
                opc = int(console.input("[bold cyan]> [/bold cyan]"))
            except ValueError:
                console.print("[bold red]Digite um número inteiro![/bold red]")
                time.sleep(1)
                limpar()
                continue

            if opc not in [i for i in range(6)]:
                console.print("[bold red]Digite um número correspondente![/bold red]")
                time.sleep(1)
                limpar()
                continue

            match opc:
                case 0:
                    console.print("[yellow]Encerrando aplicação...[/yellow]")
                    time.sleep(2)
                    return

                case 1:
                    self.carregar_imagem()
                case 2:
                    self.selecionar_imagem()
                case 3:
                    self.baixar_imagem()
                case 4:
                    self.aplicar_filtro()
                case 5:
                    self.listar_imagens()

            limpar()

    def carregar_imagem(self):
        if self.imagem_obj:
            self.imagem_obj.abrir_imagem()
            self.copiar_para_imagens()
        else:
            console.print("[yellow]Não há nenhuma imagem registrada![/yellow]")
            time.sleep(1)

    def copiar_para_imagens(self):
        '''Salva uma cópia da imagem original na pasta imagens'''
        try:
            origem = Path(self.caminho_atual)
            pasta = Path("imagens")
            pasta.mkdir(exist_ok=True)

            destino = pasta / origem.name
            contador = 1
            # se houver outra imagem diferente com o mesmo nome, numera a nova
            while destino.exists() and not filecmp.cmp(origem, destino, shallow=False):
                destino = pasta / f"{origem.stem}_{contador}{origem.suffix}"
                contador += 1

            if not destino.exists():
                shutil.copy2(origem, destino)
                console.print(f"[green]Cópia salva em: {destino}[/green]")
            else:
                console.print(f"[yellow]A imagem já está em: {destino}[/yellow]")
        except OSError as erro:
            console.print(f"[bold red]ERRO ao copiar a imagem: {erro}[/bold red]")

        time.sleep(1.5)

    def baixar_imagem(self):
        limpar()
        console.print(Panel("[bold]Baixar Imagem da Internet[/bold]", border_style="blue"))
        url = console.input("Informe a URL da imagem: ").strip().strip("\"")
        imagem, caminho = self.downloader.baixar(url)

        if imagem:
            self.imagem_obj = imagem
            self.caminho_atual = caminho
            console.print(f"[bold green]Imagem salva em: {caminho}[/bold green]")

        time.sleep(2.5)

    def selecionar_imagem(self):
        limpar()
        console.print(Panel("[bold]Selecionar Imagem[/bold]", border_style="blue"))
        try:
            caminho = console.input("Informe um caminho para a imagem: ").strip().strip("\"")
            self.imagem_obj = Imagem(caminho)
            self.caminho_atual = caminho
            console.print("[bold green]Imagem selecionada com sucesso![/bold green]")
        except FileNotFoundError as erro:
            console.print(f"[bold red]{erro}[/bold red]")
        except UnidentifiedImageError as erro:
            console.print(f"[bold red]{erro}[/bold red]")
        except ValueError as erro:
            console.print(f"[bold red]{erro}[/bold red]")
        except OSError as erro:
            console.print(f"[bold red]{erro}[/bold red]")


        time.sleep(1.5)

    def aplicar_filtro(self):
        if self.imagem_obj is None:
            console.print("[yellow]Não há nenhuma imagem registrada![/yellow]")
            time.sleep(1)
            return

        imagemFiltrada = None

        while True:
            limpar()
            self.mostrar_filtros()
            try:
                opc = int(console.input("[bold cyan]> [/bold cyan]"))
            except ValueError:
                console.print("[bold red]Digite um número inteiro![/bold red]")
                time.sleep(1)
                limpar()
                continue

            if opc not in [i for i in range(7)]:
                console.print("[bold red]Digite um número correspondente![/bold red]")
                time.sleep(1)
                limpar()
                continue

            match opc:
                case 0:
                    return
                case 1:
                    imagemFiltrada = EscalaCinza.escala_cinza(self.caminho_atual)
                case 2:
                    imagemFiltrada = PretoBranco.preto_branco(self.caminho_atual)
                case 3:
                    imagemFiltrada = Cartoon.cartoon(self.caminho_atual)
                case 4:
                    imagemFiltrada = Negativo.negativo(self.caminho_atual)
                case 5:
                    imagemFiltrada = Contorno.contorno(self.caminho_atual)
                case 6:
                    imagemFiltrada = Blurred.blurred(self.caminho_atual)
            if imagemFiltrada is None:
                time.sleep(1.5)
                continue

            while True:
                confirmacao = console.input("[bold yellow]Confirma alteração? (SIM/NÃO): [/bold yellow]").strip().upper()

                if confirmacao not in ['SIM', 'NÃO']:
                    console.print("[bold red]Digite uma resposta válida![/bold red]")
                    time.sleep(1)
                    continue

                if confirmacao in ['SIM']:
                    self.salvar_imagem(imagemFiltrada)
                    return
                else:
                    break

    def salvar_imagem(self, imagemFiltrada):
        try:    
            if imagemFiltrada:
                caminho_salvo = imagemFiltrada.salvar()
                console.print(f"[bold green]Imagem Salva em : {caminho_salvo}[/]")
                time.sleep(1.5)
        except (OSError, ValueError, PermissionError) as erro:
            console.print(f"[bold red] Erro ao salvar a imagem: {erro}[/]")
            time.sleep(1.5)

    def listar_imagens(self):
        try:
            limpar()
            diretorio = Path("imagens")

            imagens = [
                arquivo for arquivo in diretorio.iterdir()
                if arquivo.is_file() and arquivo.suffix.lower() in (".jpg", ".jpeg", ".png")
            ]

            if not imagens:
                console.print("[yellow]Nenhuma imagem encontrada![/yellow]")
                time.sleep(2)
                return

            tabela = Table(title="Imagens Disponíveis")
            tabela.add_column("Nome do Arquivo", style="cyan")
            tabela.add_column("Caminho Completo", style="white")

            for imagem in sorted(imagens):
                tabela.add_row(imagem.name, str(imagem.resolve()))

            console.print(tabela)
            console.input("\n[dim]Pressione Enter para continuar...[/dim]")
        except (PermissionError, FileNotFoundError):
            console.print("[yellow]Erro: A pasta imagens ou não foi criada ou não pôde ser acessada")
            time.sleep(2)


if __name__ == '__main__':
    try:
        limpar()
        menu = Menu()
        menu.executar()
    except KeyboardInterrupt:
        limpar()
        console.print(f"\n[yellow bold] Programa encerrado [/]\n")
        time.sleep(1)