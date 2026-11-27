const btnVoltar = document.getElementById('btn-back');
const btnOpenScreenSelector = document.getElementById('btn-open-screen-selector')

btnVoltar.addEventListener('click', async () => {
    await window.pywebview.api.back_button();
})

btnOpenScreenSelector.addEventListener('click', async () => {
    await window.pywebview.api.open_screen_select_type();
})