class arquivo_gerencial:

    def processar_gerencial_nac():
        return "NACIONAL"

    def processar_gerencial_reg():
        return "REGiONAL"
    def processar_gerencial_mov():
        return "MOVEL"

    def processar_arquivo(tipo):
        match tipo:
            case 1:
                arquivo_gerencial.processar_gerencial_nac()
            case 2:
                arquivo_gerencial.processar_gerencial_reg()
            case 3:
                arquivo_gerencial.processar_gerencial_mov()
            case _:
                print("Tipo selecionado é invalido!")