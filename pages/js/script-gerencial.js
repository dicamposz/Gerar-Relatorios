const btnCallRelatory = document.getElementById('btn-call-relatory')

const callSelected = document.getElementById('call-selected')
const typeObjectSelected = document.getElementById('type-object-selected')

btnCallRelatory.addEventListener('click', async () => {
    const resposta = await window.pywebview.api.select_arquivo();

    if (resposta) {
        callSelected.textContent = resposta
    }
})



