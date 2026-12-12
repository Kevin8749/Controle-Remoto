from rich import print
from rich.panel import Panel
class ControleRemoto:
    def __init__(self):
        self.button = False
        self.canal = 1
        self.Volume = 1
    def ligar(self):
        self.button = True
        print("Tv ligada!")
    def desligar(self):
        self.button = False
    def auemntar_volume(self):
        if not self.button:
            return print("Tv desligada!")
        self.Volume += 1
        if self.Volume > 5:
            self.Volume = 5
            print("O volume está no máximo, não dá para aumentar mais!")
    def diminuir_volume(self):
        if not self.button:
            return print("Tv desligada!") # quebra a função e retorna um print
        self.Volume -= 1
        if self.Volume < 1:
            self.Volume = 1
    def avançar_canal(self):
        if not self.button:
            return print("Tv desligada!") # quebra a função e retorna um print
        self.canal += 1
        if self.canal > 5:
            self.canal = 1
    def voltar_canal(self):
        if not self.button:
            return print("Tv desligada!") # quebra a função e retorna um print
        self.canal -= 1
        if self.canal < 1:
            self.canal = 5
        
    def interface(self):
        # ESTADO DA TV!
        if not self.button:
            print(Panel("📵 [bold red]A Tv está desligada[Se quiser ligar selecione @][/]", title="[Tv]", expand=False))
        else: 
            # INTERFACE DO CANAL!
            Canais = [1,2,3,4,5]
            Canal = "  ".join(
            f"\033[1;30;43m {canal} \033[m"
            if canal == self.canal else f"{canal}"
            for canal in Canais
            )
            # INTERFACE DO VOLUME
            espacos = "  " * self.Volume
            print(Panel(f"CANAL =  {Canal}\nVOLUME = \033[1;30;42m{espacos}\033[m",title="[Tv]", expand=False))
        
        