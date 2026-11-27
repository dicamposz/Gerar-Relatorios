import webview
import tkinter as tk
from tkinter import filedialog
from modules import ficha
from modules import retorno

arquivos =  []

class Api:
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
        global minitela
        minitela = webview.create_window(
            'Escolha o tipo do relatório', url='pages/type.html', 
            js_api=Api, width=300, height=300,
            resizable=False, x=700, y=200)


    def select_type(valor_tipo):
        global type_relatory
        type_relatory = valor_tipo
        type_relatory = int(type_relatory)
        print(type_relatory)
        if type_relatory != 0:
            minitela.destroy()

       
    def back_button():
        arquivos.clear()
        type_relatory = 0

    #metodos que ligam a classes para processar os metodos dessas classes


    def processador_ficha():
        resposta =  ficha.Arquivo_ficha.processar_arquivo()
        return resposta


    def processador_gerencial(tipo):
        resposta = retorno.Arquivo_retorno.processar_arquivo(tipo)
        return resposta

api_console = Api()


webview.create_window(
    'Gerar relatórios', url='pages/chooser.html', 
    js_api=Api, width=600, height=650,
    resizable=False, x=500, y=100)
webview.start()

