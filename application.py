import webview
import tkinter as tk
from tkinter import filedialog
from modules import ficha
from modules import retorno

arquivos =  []
type_relatory = 0

class api:
    def select_arquivo():
        root = tk.Tk()
        root.withdraw()

        root.attributes('-topmost', True)
        
        caminho_arquivo = filedialog.askopenfilename(
            title="Selecione um arquivo",
            filetypes=[("Arquivos Excel e CSV", "*.xlsx *.csv")]
        )

        if caminho_arquivo != '':
            arquivos.append(caminho_arquivo)

        root.destroy() 

        print(arquivos) 
        print(len(arquivos))
        return caminho_arquivo

    def open_screen_select_type():
        print("Clicou")
        webview.create_window(
            'Escolha o tipo do relatório', url='pages/type.html', 
            js_api=api, width=300, height=300,
            resizable=False, x=700, y=200)
        webview.start()


    def select_type(valor_tipo):
        type_relatory = valor_tipo
        print(type_relatory)

    def back_button():
        arquivos.clear()

    #metodos que ligam a classes para processar os metodos dessas classes

    def processador_ficha():
        resposta =  ficha.arquivo_ficha.processar_arquivo()
        return resposta

    def processador_gerencial(tipo):
        resposta = retorno.arquivo_retorno.processar_arquivo(tipo)
        return resposta

webview.create_window(
    'Gerar relatórios', url='pages/chooser.html', 
    js_api=api, width=600, height=600,
    resizable=False, x=500, y=100)
webview.start()

