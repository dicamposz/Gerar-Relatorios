const btnNac = document.getElementById('btn-nac')
const btnReg = document.getElementById('btn-reg')
const btnMov = document.getElementById('btn-mov')

let valorTipo = 0;

btnNac.addEventListener('click', async () => {
    valorTipo = 1

    resposta = await window.pywebview.api.select_type(valorTipo);



})