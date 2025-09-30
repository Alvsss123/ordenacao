import tkinter as tk
import random


# Geração de dados aleatórios
def gerar_lista(tamanho=20, valor_maximo=100):
    return [random.randint(1, valor_maximo) for _ in range(tamanho)]

# Classe que implementa o Bubble Sort passo a passo
class BubbleSortAnimado:
    def __init__(self, lista):
        self.lista = lista
        self.i = 0
        self.j = 0
        self.ordenado = False

    def passo(self):
       
        if self.i < len(self.lista) - 1:
            if self.j < len(self.lista) - self.i - 1:
                trocou = False
                if self.lista[self.j] > self.lista[self.j + 1]:
                    # Troca os elementos
                    self.lista[self.j], self.lista[self.j + 1] = self.lista[self.j + 1], self.lista[self.j]
                    trocou = True
                indices = (self.j, self.j + 1)
                self.j += 1
                return self.lista, indices, trocou
            else:
                self.j = 0
                self.i += 1
                return self.lista, None, False
        else:
            self.ordenado = True
            return self.lista, None, False

# Parâmetros visuais
LARGURA_CANVAS = 650
ALTURA_CANVAS = 450
NUM_ELEMENTOS = 20
VALOR_MAXIMO = 200

# Inicializa lista e algoritmo
lista = gerar_lista(NUM_ELEMENTOS)
sorter = BubbleSortAnimado(lista)

# Criação da janela principal
root = tk.Tk()
root.title("Visualização de Ordenação - Bubble Sort")

# Canvas para desenhar as barras
canvas = tk.Canvas(root, width=LARGURA_CANVAS, height=ALTURA_CANVAS, bg="white")
canvas.pack()

# Função para desenhar as barras no Canvas
def desenhar_barras(lista, destaque=None):
    canvas.delete("all")
    largura_barra = LARGURA_CANVAS / len(lista)
    for i, valor in enumerate(lista):
        x0 = i * largura_barra
        y0 = ALTURA_CANVAS - (valor / VALOR_MAXIMO * ALTURA_CANVAS)
        x1 = (i + 1) * largura_barra
        y1 = ALTURA_CANVAS
        cor = "purple" if destaque and i in destaque else "green"
        canvas.create_rectangle(x0, y0, x1, y1, fill=cor)
        canvas.create_text(x0 + largura_barra / 2, y0 - 10, text=str(valor), font=("Arial", 8))

# Função de animação passo a passo
def animar():
    if not sorter.ordenado:
        nova_lista, destaque, trocou = sorter.passo()
        desenhar_barras(nova_lista, destaque)
        root.after(50, animar)  # Delay de 100ms entre os passos
    else:
        desenhar_barras(sorter.lista)

# Botão para iniciar a ordenação
btn_iniciar = tk.Button(root, text="Começar a Ordenação", command=animar)
btn_iniciar.pack(pady=10)

# Função para atualizar com nova lista aleatória
def atualizar_lista():
    global sorter
    nova_lista = gerar_lista(NUM_ELEMENTOS, VALOR_MAXIMO)
    sorter = BubbleSortAnimado(nova_lista)
    desenhar_barras(nova_lista)

# Botão para atualizar a lista
btn_atualizar = tk.Button(root, text="Nova Lista Aleatória", command=atualizar_lista)
btn_atualizar.pack(pady=5)

# Desenho inicial da lista
desenhar_barras(lista)

# Inicia o loop da interface
root.mainloop()

