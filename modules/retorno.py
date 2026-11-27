class Arquivo_retorno:
    
    def processar_retorno_nac():
        ...  
    
    def processar_retorno_reg():
        ...
    
    def processar_retorno_mov():
        ...

    def processar_arquivo(tipo):
        match tipo:
            case 1:
                Arquivo_retorno.processar_retorno_nac()
            case 2:
                Arquivo_retorno.processar_retorno_reg()
            case 3:
                Arquivo_retorno.processar_retorno_mov()
            case _:
                print("Tipo selecionado é invalido!")
