const btnVoltar = document.getElementById('btn-back');

btnVoltar.addEventListener('click', async () => {
    await window.pywebview.api.back_button();
})