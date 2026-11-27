class arquivo_retorno:
    
    def processar_retorno_nac():
        ...  
    
    def processar_retorno_reg():
        ...
    
    def processar_retorno_mov():
        ...

    def processar_arquivo(tipo):
        match tipo:
            case 1:
                arquivo_retorno.processar_retorno_nac()
            case 2:
                arquivo_retorno.processar_retorno_reg()
            case 3:
                arquivo_retorno.processar_retorno_mov()
            case _:
                print("Tipo selecionado é invalido!")
