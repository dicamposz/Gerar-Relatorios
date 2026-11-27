const btnNac = document.getElementById('btn-nac');
const btnReg = document.getElementById('btn-reg');
const btnMov = document.getElementById('btn-mov');


let valorTipo = 0;

btnNac.addEventListener('click', async () => {
    valorTipo = 1;

    
    const resposta = await window.pywebview.api.select_type(valorTipo);
    
});

btnReg.addEventListener('click', async () => {
    valorTipo = 2;

    const resposta = await window.pywebview.api.select_type(valorTipo);
    
});

btnMov.addEventListener('click', async () => {
    valorTipo = 3;

    const resposta = await window.pywebview.api.select_type(valorTipo);
    
});