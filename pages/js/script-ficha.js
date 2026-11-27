const btnMailingNac = document.getElementById('mailing-nac');
const btnMailingReg = document.getElementById('mailing-reg');
const btnMailingMov = document.getElementById('mailing-mov');

const btnSelectAceitesFixa = document.getElementById('btn-select-fixa');
const btnSelectAceitesMov = document.getElementById('btn-select-mov');

const btnProcessRelatory = document.getElementById('btn-process-relatory');

const tittleFixAceites = document.getElementById('aceites-fix-change');
const tittleMovAceites = document.getElementById('aceites-mov-change');


let acFix = 0;
let acMov = 0;
let mNac = 0;
let mReg = 0;
let mMov = 0;
let teste = 1;

btnSelectAceitesFixa.addEventListener('click', async () => {
    const resposta = await window.pywebview.api.select_arquivo();

    if (resposta) {
        acFix = 1;
        tittleFixAceites.textContent = resposta;
    }
})

btnSelectAceitesMov.addEventListener('click', async () => {
    if (acFix === 1) {
        const resposta = await window.pywebview.api.select_arquivo()

        if (resposta) {
            acMov = 1;
            tittleMovAceites.textContent = resposta;
        }
    }else{
        alert("Selecione o arquivo anterior!")
    }
})


btnMailingNac.addEventListener('click', async () => {
    if (acFix === 1 && acMov === 1) {
        const resposta = await window.pywebview.api.select_arquivo()

        if (resposta) {
            mNac = 1;
            btnMailingNac.style.backgroundColor = '#2ecc71';
        }
    }else{
        alert("Selecione o arquivo anterior!")
    }
})

btnMailingReg.addEventListener('click', async () => {
    if (acFix === 1 && acMov === 1 && mNac === 1) {
        const resposta = await window.pywebview.api.select_arquivo()

        if (resposta) {
            mReg = 1;
            btnMailingReg.style.backgroundColor = '#2ecc71';
        }
    }else{
        alert("Selecione o arquivo anterior!")
    }
})

btnMailingMov.addEventListener('click', async () => {
    if (acFix === 1 && acMov === 1 && mNac === 1 && mReg === 1) {
        const resposta = await window.pywebview.api.select_arquivo()

        if (resposta) {
            mMov = 1;
            btnMailingMov.style.backgroundColor = '#2ecc71';
        }
    }else{
        alert("Selecione o arquivo anterior!")
    }
})


btnProcessRelatory.addEventListener('click', async () => {
    if (acFix === 1 && acMov === 1 && mNac === 1 && mReg === 1 && mMov === 1) {
        const resposta = await window.pywebview.api.processador_ficha();

        alert(resposta);
    } else {
        alert('Selecione todos os arquivos para poder processar o relatório!!')
    }
})


