/*
 * Sistema: Simulador Imobiliário Inteligente
 * Autora: Vanusavomes-dev
 * Arquivo: src/static/script.js
 * Versão: 1.0
 *
 * Integração do formulário com a API Flask.
 */

document.addEventListener("DOMContentLoaded", function () {

    var form =
        document.getElementById("simuladorForm");

    var resultadoDiv =
        document.getElementById("resultado");

    var selectFgts =
        document.getElementById("fgts");

    var grupoValorFgts =
        document.getElementById("grupo-valor-fgts");

    var inputValorFgts =
        document.getElementById("valor_fgts");

    var campoLinhaCredito =
        document.getElementById("linha_credito");

    var botaoImprimir =
        document.getElementById(
            "container-botao-imprimir"
        );

    var btnImprimir =
        document.getElementById("btn-imprimir");

    var campoTelefone =
        document.getElementById("telefone");

    var selectPaisTelefone =
        document.getElementById("telefone_pais");

    var campoTelefoneE164 =
        document.getElementById("telefone_e164");

    var mensagemTelefone =
        document.getElementById("telefone_mensagem");

    var bandeiraTelefone =
        document.getElementById("telefone-bandeira");

    var campoCpf =
        document.getElementById("cpf");

    var campoEmail =
        document.getElementById("email");

    var campoDataNascimento =
        document.getElementById("data_nascimento");

    var mensagemCpf =
        document.getElementById("cpf_mensagem");

    var mensagemEmail =
        document.getElementById("email_mensagem");

    var mensagemDataNascimento =
        document.getElementById(
            "data_nascimento_mensagem"
        );


    function criarMensagemCampo(
        campo,
        id,
        classe
    ) {

        if (!campo) {
            return null;
        }

        var mensagem =
            document.getElementById(id);

        if (mensagem) {
            return mensagem;
        }

        mensagem =
            document.createElement("small");

        mensagem.id =
            id;

        mensagem.className =
            classe;

        mensagem.setAttribute(
            "aria-live",
            "polite"
        );

        campo.parentNode.insertBefore(
            mensagem,
            campo.nextSibling
        );

        return mensagem;
    }


    mensagemDataNascimento =
        criarMensagemCampo(
            campoDataNascimento,
            "data_nascimento_mensagem",
            "validacao-campo"
        );


    function limparMensagem(
        mensagem
    ) {

        if (!mensagem) {
            return;
        }

        mensagem.textContent =
            "";

        mensagem.className =
            "validacao-campo";
    }


    function mostrarMensagem(
        mensagem,
        valido,
        textoValido,
        textoInvalido
    ) {

        if (!mensagem) {
            return;
        }

        if (valido) {

            mensagem.textContent =
                textoValido;

            mensagem.className =
                "validacao-campo validacao-sucesso";

        } else {

            mensagem.textContent =
                textoInvalido;

            mensagem.className =
                "validacao-campo validacao-erro";
        }
    }


    function validarCPF(
        valor
    ) {

        var cpf =
            String(valor || "")
                .replace(/\D/g, "");

        if (cpf.length !== 11) {
            return false;
        }

        if (
            /^(\d)\1{10}$/.test(cpf)
        ) {
            return false;
        }

        var soma =
            0;

        for (
            var i = 0;
            i < 9;
            i++
        ) {

            soma +=
                Number(
                    cpf.charAt(i)
                ) *
                (10 - i);
        }

        var resto =
            soma % 11;

        var digito1 =
            resto < 2
                ? 0
                : 11 - resto;

        if (
            digito1 !==
            Number(
                cpf.charAt(9)
            )
        ) {
            return false;
        }

        soma =
            0;

        for (
            var j = 0;
            j < 10;
            j++
        ) {

            soma +=
                Number(
                    cpf.charAt(j)
                ) *
                (11 - j);
        }

        resto =
            soma % 11;

        var digito2 =
            resto < 2
                ? 0
                : 11 - resto;

        return (
            digito2 ===
            Number(
                cpf.charAt(10)
            )
        );
    }


    function validarCPFVisual() {

        if (!campoCpf) {
            return false;
        }

        var valor =
            campoCpf.value.trim();

        if (!valor) {

            limparMensagem(
                mensagemCpf
            );

            return false;
        }

        var valido =
            validarCPF(valor);

        mostrarMensagem(
            mensagemCpf,
            valido,
            "CPF válido.",
            "CPF inválido."
        );

        return valido;
    }


    if (campoCpf) {

        campoCpf.addEventListener(
            "input",
            function () {

                limparMensagem(
                    mensagemCpf
                );
            }
        );

        campoCpf.addEventListener(
            "blur",
            function () {

                validarCPFVisual();
            }
        );
    }


    function validarEmail(
        valor
    ) {

        var email =
            String(valor || "")
                .trim();

        if (!email) {
            return false;
        }

        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/
            .test(email);
    }


    function validarEmailVisual() {

        if (!campoEmail) {
            return false;
        }

        var valor =
            campoEmail.value.trim();

        if (!valor) {

            limparMensagem(
                mensagemEmail
            );

            return false;
        }

        var valido =
            validarEmail(valor);

        mostrarMensagem(
            mensagemEmail,
            valido,
            "E-mail válido.",
            "E-mail inválido."
        );

        return valido;
    }


    if (campoEmail) {

        campoEmail.addEventListener(
            "input",
            function () {

                limparMensagem(
                    mensagemEmail
                );
            }
        );

        campoEmail.addEventListener(
            "blur",
            function () {

                validarEmailVisual();
            }
        );
    }


    function validarDataNascimento(
        valor
    ) {

        if (!valor) {
            return false;
        }

        var partes =
            valor.split("-");

        if (partes.length !== 3) {
            return false;
        }

        var ano =
            Number(partes[0]);

        var mes =
            Number(partes[1]);

        var dia =
            Number(partes[2]);

        if (
            !ano ||
            !mes ||
            !dia
        ) {
            return false;
        }

        var data =
            new Date(
                ano,
                mes - 1,
                dia
            );

        if (
            data.getFullYear() !== ano ||
            data.getMonth() !== mes - 1 ||
            data.getDate() !== dia
        ) {
            return false;
        }

        var hoje =
            new Date();

        hoje.setHours(
            0,
            0,
            0,
            0
        );

        if (data > hoje) {
            return false;
        }

        return true;
    }


    function validarDataNascimentoVisual() {

        if (!campoDataNascimento) {
            return false;
        }

        var valor =
            campoDataNascimento.value;

        if (!valor) {

            limparMensagem(
                mensagemDataNascimento
            );

            return false;
        }

        var valido =
            validarDataNascimento(
                valor
            );

        mostrarMensagem(
            mensagemDataNascimento,
            valido,
            "Data de nascimento válida.",
            "Data de nascimento inválida."
        );

        return valido;
    }


    if (campoDataNascimento) {

        campoDataNascimento.addEventListener(
            "change",
            function () {

                validarDataNascimentoVisual();
            }
        );

        campoDataNascimento.addEventListener(
            "blur",
            function () {

                validarDataNascimentoVisual();
            }
        );
    }


    var paisesPermitidos = [
        "BR",
        "US",
        "CA",
        "PT",
        "AR",
        "UY",
        "PY",
        "CL",
        "CO",
        "PE",
        "MX",
        "GB",
        "IE",
        "FR",
        "DE",
        "ES",
        "IT",
        "CH",
        "AT",
        "BE",
        "NL",
        "AU",
        "NZ",
        "JP",
        "CN",
        "KR",
        "IN",
        "AE",
        "IL",
        "ZA"
    ];


    function atualizarBandeiraTelefone() {

        if (
            !selectPaisTelefone ||
            !bandeiraTelefone
        ) {
            return;
        }

        var pais =
            selectPaisTelefone.value
                .toUpperCase();

        if (
            paisesPermitidos.indexOf(pais) === -1
        ) {
            pais = "BR";
        }

        bandeiraTelefone.src =
            "/static/flags/" +
            pais +
            ".svg";

        bandeiraTelefone.alt =
            "Bandeira " +
            pais;

        if (campoTelefone) {

            if (pais === "BR") {

                campoTelefone.placeholder =
                    "(11) 99999-9999";

            } else {

                campoTelefone.placeholder =
                    "Digite o número";
            }
        }
    }


    function obterPaisTelefone() {

        if (!selectPaisTelefone) {
            return "BR";
        }

        var pais =
            selectPaisTelefone.value
                .toUpperCase();

        if (
            paisesPermitidos.indexOf(pais) === -1
        ) {
            return "BR";
        }

        return pais;
    }


    function obterCodigoTelefone() {

        if (!selectPaisTelefone) {
            return "";
        }

        var optionSelecionada =
            selectPaisTelefone.options[
                selectPaisTelefone.selectedIndex
            ];

        if (!optionSelecionada) {
            return "";
        }

        return (
            optionSelecionada.getAttribute(
                "data-calling-code"
            ) || ""
        );
    }


    atualizarBandeiraTelefone();


    if (selectPaisTelefone) {

        selectPaisTelefone.addEventListener(
            "change",
            function () {

                atualizarBandeiraTelefone();

                limparEstadoTelefone();

                if (campoTelefone) {

                    campoTelefone.value =
                        "";
                }
            }
        );
    }


    function limparEstadoTelefone() {

        if (campoTelefoneE164) {

            campoTelefoneE164.value =
                "";
        }

        if (mensagemTelefone) {

            mensagemTelefone.textContent =
                "";

            mensagemTelefone.className =
                "telefone-mensagem";
        }
    }


    function bibliotecaTelefoneDisponivel() {

        return (
            typeof libphonenumber !==
                "undefined" &&
            typeof libphonenumber
                .parsePhoneNumberFromString ===
                "function"
        );
    }


    function analisarTelefone() {

        if (!campoTelefone) {
            return null;
        }

        if (
            !bibliotecaTelefoneDisponivel()
        ) {

            console.error(
                "A biblioteca libphonenumber-js não foi carregada."
            );

            return null;
        }

        var valor =
            campoTelefone.value.trim();

        if (!valor) {
            return null;
        }

        var pais =
            obterPaisTelefone();

        try {

            return (
                libphonenumber
                    .parsePhoneNumberFromString(
                        valor,
                        pais
                    ) || null
            );

        } catch (erro) {

            console.error(
                "Erro ao analisar o telefone:",
                erro
            );

            return null;
        }
    }


    function validarTelefone() {

        if (!campoTelefone) {
            return false;
        }

        var valor =
            campoTelefone.value.trim();

        if (!valor) {

            limparEstadoTelefone();

            return false;
        }

        var numero =
            analisarTelefone();

        if (!numero) {

            if (mensagemTelefone) {

                mensagemTelefone.textContent =
                    "Telefone inválido.";

                mensagemTelefone.className =
                    "telefone-mensagem telefone-erro";
            }

            if (campoTelefoneE164) {

                campoTelefoneE164.value =
                    "";
            }

            return false;
        }

        if (!numero.isValid()) {

            if (mensagemTelefone) {

                mensagemTelefone.textContent =
                    "Telefone inválido.";

                mensagemTelefone.className =
                    "telefone-mensagem telefone-erro";
            }

            if (campoTelefoneE164) {

                campoTelefoneE164.value =
                    "";
            }

            return false;
        }

        var numeroE164 =
            numero.number;

        var quantidadeDigitos =
            numeroE164
                .replace(/\D/g, "")
                .length;

        if (
            quantidadeDigitos > 15
        ) {

            if (mensagemTelefone) {

                mensagemTelefone.textContent =
                    "Telefone inválido.";

                mensagemTelefone.className =
                    "telefone-mensagem telefone-erro";
            }

            if (campoTelefoneE164) {

                campoTelefoneE164.value =
                    "";
            }

            return false;
        }

        if (campoTelefoneE164) {

            campoTelefoneE164.value =
                numeroE164;
        }

        if (mensagemTelefone) {

            mensagemTelefone.textContent =
                "Telefone válido.";

            mensagemTelefone.className =
                "telefone-mensagem telefone-sucesso";
        }

        return true;
    }


    if (campoTelefone) {

        campoTelefone.addEventListener(
            "input",
            function () {

                limparEstadoTelefone();
            }
        );

        campoTelefone.addEventListener(
            "blur",
            function () {

                validarTelefone();
            }
        );
    }


    function normalizarLinhaCredito() {

        if (!campoLinhaCredito) {
            return "MCMV FGTS";
        }

        var valor =
            String(
                campoLinhaCredito.value || ""
            )
                .trim()
                .toUpperCase();

        var optionSelecionada =
            campoLinhaCredito.options[
                campoLinhaCredito.selectedIndex
            ];

        var textoOpcao =
            optionSelecionada
                ? String(
                    optionSelecionada.textContent || ""
                )
                    .trim()
                    .toUpperCase()
                : "";

        var linha =
            valor ||
            textoOpcao;

        if (
            linha === "MCMV FGTS" ||
            linha === "MCMV - FGTS" ||
            linha === "MCMV/FGTS" ||
            linha === "FGTS" ||
            linha === "MINHA CASA MINHA VIDA FGTS" ||
            linha === "MINHA CASA MINHA VIDA - FGTS" ||
            linha === "MINHA CASA, MINHA VIDA FGTS" ||
            linha === "MINHA CASA, MINHA VIDA - FGTS" ||
            linha === "MINHA CASA MINHA VIDA — FGTS" ||
            linha === "MINHA CASA, MINHA VIDA — FGTS"
        ) {
            return "MCMV FGTS";
        }

        if (
            linha === "MCMV SEM FGTS" ||
            linha === "MCMV - SEM FGTS" ||
            linha === "MINHA CASA MINHA VIDA SEM FGTS" ||
            linha === "MINHA CASA MINHA VIDA - SEM FGTS" ||
            linha === "MINHA CASA, MINHA VIDA SEM FGTS" ||
            linha === "MINHA CASA, MINHA VIDA - SEM FGTS" ||
            linha === "MINHA CASA MINHA VIDA — SEM FGTS" ||
            linha === "MINHA CASA, MINHA VIDA — SEM FGTS"
        ) {
            return "MCMV SEM FGTS";
        }

        if (
            linha === "SBPE"
        ) {
            return "SBPE";
        }

        if (
            linha === "MCMV"
        ) {

            if (
                textoOpcao.indexOf("SEM FGTS") !== -1
            ) {
                return "MCMV SEM FGTS";
            }

            return "MCMV FGTS";
        }

        if (
            linha.indexOf("SBPE") !== -1
        ) {
            return "SBPE";
        }

        if (
            linha.indexOf("SEM FGTS") !== -1
        ) {
            return "MCMV SEM FGTS";
        }

        if (
            linha.indexOf("FGTS") !== -1
        ) {
            return "MCMV FGTS";
        }

        if (
            linha.indexOf("MCMV") !== -1 ||
            linha.indexOf("MINHA CASA") !== -1
        ) {
            return "MCMV FGTS";
        }

        return "MCMV FGTS";
    }


    function obterPossuiFgtsInterno(
        linhaCredito
    ) {

        if (
            linhaCredito === "MCMV FGTS"
        ) {
            return true;
        }

        if (
            linhaCredito === "MCMV SEM FGTS"
        ) {
            return false;
        }

        if (
            linhaCredito === "SBPE"
        ) {
            return false;
        }

        return false;
    }


    function atualizarCampoFgts() {

        if (grupoValorFgts) {

            grupoValorFgts.style.display =
                "none";
        }

        if (selectFgts) {

            selectFgts.style.display =
                "none";
        }
    }


    function atualizarControleFgtsPorLinha() {

        var linhaCredito =
            normalizarLinhaCredito();

        var possuiFgtsInterno =
            obterPossuiFgtsInterno(
                linhaCredito
            );

        if (campoLinhaCredito) {

            campoLinhaCredito.dataset.linhaCreditoNormalizada =
                linhaCredito;

            campoLinhaCredito.dataset.cotistaFgts =
                possuiFgtsInterno
                    ? "true"
                    : "false";
        }

        if (inputValorFgts) {

            inputValorFgts.value =
                "0";
        }

        atualizarCampoFgts();
    }


    if (selectFgts) {

        selectFgts.addEventListener(
            "change",
            function () {

                atualizarControleFgtsPorLinha();
            }
        );
    }


    if (campoLinhaCredito) {

        campoLinhaCredito.addEventListener(
            "change",
            function () {

                atualizarControleFgtsPorLinha();
            }
        );
    }


    atualizarControleFgtsPorLinha();


    function parseMoeda(
        valor
    ) {

        if (
            valor === null ||
            valor === undefined ||
            valor === ""
        ) {
            return 0;
        }

        if (
            typeof valor ===
            "number"
        ) {

            return Number.isFinite(
                valor
            )
                ? valor
                : 0;
        }

        var texto =
            String(valor).trim();

        if (!texto) {
            return 0;
        }

        texto =
            texto
                .replace(
                    /R\$/gi,
                    ""
                )
                .replace(
                    /\s/g,
                    ""
                );

        if (
            texto.indexOf(",") !== -1
        ) {

            texto =
                texto
                    .replace(
                        /\./g,
                        ""
                    )
                    .replace(
                        ",",
                        "."
                    );

        } else {

            var pontos =
                (
                    texto.match(
                        /\./g
                    ) || []
                ).length;

            if (pontos > 1) {

                texto =
                    texto.replace(
                        /\./g,
                        ""
                    );
            }
        }

        var numero =
            Number(texto);

        return Number.isFinite(
            numero
        )
            ? numero
            : 0;
    }


    function formatarMoeda(
        valor
    ) {

        var numero =
            Number(valor);

        if (
            !Number.isFinite(numero)
        ) {
            numero = 0;
        }

        return numero.toLocaleString(
            "pt-BR",
            {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            }
        );
    }


    function formatarPercentual(
        valor
    ) {

        var numero =
            Number(valor);

        if (
            !Number.isFinite(numero)
        ) {
            return "0%";
        }

        return (
            numero.toLocaleString(
                "pt-BR",
                {
                    minimumFractionDigits: 0,
                    maximumFractionDigits: 2
                }
            ) +
            "%"
        );
    }


    function converterDataParaAPI(
        dataISO
    ) {

        if (!dataISO) {
            return "";
        }

        var partes =
            dataISO.split("-");

        if (
            partes.length !== 3
        ) {
            return "";
        }

        var ano =
            partes[0];

        var mes =
            partes[1];

        var dia =
            partes[2];

        if (
            ano.length !== 4 ||
            mes.length !== 2 ||
            dia.length !== 2
        ) {
            return "";
        }

        return (
            dia +
            "/" +
            mes +
            "/" +
            ano
        );
    }


    function formatarDataApresentacao(
        data
    ) {

        if (!data) {
            return "Não informado";
        }

        var texto =
            String(data).trim();

        if (!texto) {
            return "Não informado";
        }

        if (
            /^\d{4}-\d{2}-\d{2}$/.test(texto)
        ) {

            var partesISO =
                texto.split("-");

            return (
                partesISO[2] +
                "/" +
                partesISO[1] +
                "/" +
                partesISO[0]
            );
        }

        if (
            /^\d{2}\/\d{2}\/\d{4}$/.test(texto)
        ) {
            return texto;
        }

        return texto;
    }


    function escaparHTML(
        valor
    ) {

        if (
            valor === null ||
            valor === undefined
        ) {
            return "";
        }

        return String(valor)
            .replace(
                /&/g,
                "&amp;"
            )
            .replace(
                /</g,
                "&lt;"
            )
            .replace(
                />/g,
                "&gt;"
            )
            .replace(
                /"/g,
                "&quot;"
            )
            .replace(
                /'/g,
                "&#039;"
            );
    }


    if (!form) {

        console.error(
            "O formulário #simuladorForm não foi encontrado."
        );

        return;
    }


    form.addEventListener(
        "submit",
        async function (evento) {

            evento.preventDefault();

            var campoNome =
                document.getElementById("nome");

            var campoCpf =
                document.getElementById("cpf");

            var campoDataNascimento =
                document.getElementById(
                    "data_nascimento"
                );

            var campoEmail =
                document.getElementById("email");

            var campoQuantidadePessoas =
                document.getElementById(
                    "quantidade_pessoas"
                );

            var campoRenda =
                document.getElementById("renda");

            var campoValorImovel =
                document.getElementById(
                    "valor_imovel"
                );

            var campoTipoImovel =
                document.getElementById(
                    "tipo_imovel"
                );

            var campoPossuiImovel =
                document.getElementById(
                    "possui_imovel"
                );

            var campoLinhaCreditoSubmit =
                document.getElementById(
                    "linha_credito"
                );

            var campoSistema =
                document.getElementById("sistema");

            var campoCidade =
                document.getElementById("cidade");

            var campoEstado =
                document.getElementById("estado");

            var nome =
                campoNome
                    ? campoNome.value.trim()
                    : "";

            var cpf =
                campoCpf
                    ? campoCpf.value.trim()
                    : "";

            var dataNascimentoCampo =
                campoDataNascimento
                    ? campoDataNascimento.value
                    : "";

            var dataNascimento =
                converterDataParaAPI(
                    dataNascimentoCampo
                );

            var email =
                campoEmail
                    ? campoEmail.value.trim()
                    : "";

            if (cpf) {
                validarCPFVisual();
            }

            if (email) {
                validarEmailVisual();
            }

            if (dataNascimentoCampo) {
                validarDataNascimentoVisual();
            }

            var telefoneValido =
                validarTelefone();

            if (!telefoneValido) {

                if (campoTelefone) {
                    campoTelefone.focus();
                }

                return;
            }

            var telefone =
                campoTelefoneE164 &&
                campoTelefoneE164.value
                    ? campoTelefoneE164.value
                    : "";

            var quantidadePessoas =
                campoQuantidadePessoas
                    ? parseInt(
                        campoQuantidadePessoas.value,
                        10
                    ) || 1
                    : 1;

            var renda =
                campoRenda
                    ? parseMoeda(
                        campoRenda.value
                    )
                    : 0;

            var valorImovel =
                campoValorImovel
                    ? parseMoeda(
                        campoValorImovel.value
                    )
                    : 0;

            var tipoImovel =
                campoTipoImovel
                    ? campoTipoImovel.value
                    : "novo";

            var possuiImovel =
                campoPossuiImovel
                    ? campoPossuiImovel.value
                    : "nao";

            var linhaCredito =
                campoLinhaCreditoSubmit
                    ? normalizarLinhaCredito()
                    : "MCMV FGTS";

            atualizarControleFgtsPorLinha();

            var possuiFgts =
                obterPossuiFgtsInterno(
                    linhaCredito
                );

            var fgtsInformado =
                0;

            if (inputValorFgts) {

                inputValorFgts.value =
                    "0";
            }

            var sistemaAmortizacao =
                campoSistema
                    ? campoSistema.value
                    : "SAC";

            var cidade =
                campoCidade
                    ? campoCidade.value
                    : "";

            var estado =
                campoEstado
                    ? campoEstado.value
                    : "SP";

            if (!nome) {

                alert(
                    "Informe o nome do cliente."
                );

                return;
            }

            if (!dataNascimento) {

                alert(
                    "Informe a data de nascimento."
                );

                return;
            }

            if (
                !validarDataNascimento(
                    dataNascimentoCampo
                )
            ) {

                alert(
                    "Informe uma data de nascimento válida."
                );

                if (campoDataNascimento) {
                    campoDataNascimento.focus();
                }

                return;
            }

            if (
                quantidadePessoas <= 0
            ) {

                alert(
                    "A quantidade de pessoas deve ser maior que zero."
                );

                return;
            }

            if (renda <= 0) {

                alert(
                    "Informe uma renda familiar maior que zero."
                );

                return;
            }

            if (valorImovel <= 0) {

                alert(
                    "Informe um valor de imóvel maior que zero."
                );

                return;
            }

            var payload = {

                nome: nome,

                cpf: cpf,

                data_nascimento:
                    dataNascimento,

                email: email,

                telefone: telefone,

                telefone_e164:
                    telefone,

                telefone_pais:
                    obterPaisTelefone(),

                telefone_codigo_pais:
                    obterCodigoTelefone(),

                quantidade_pessoas:
                    quantidadePessoas,

                renda:
                    renda,

                valor_imovel:
                    valorImovel,

                tipo_imovel:
                    tipoImovel,

                possui_imovel:
                    possuiImovel,

                possui_fgts:
                    possuiFgts,

                fgts_informado:
                    fgtsInformado,

                linha_credito:
                    linhaCredito,

                sistema_amortizacao:
                    sistemaAmortizacao,

                cidade:
                    cidade,

                estado:
                    estado
            };

            var botaoSubmit =
                form.querySelector(
                    'button[type="submit"]'
                );

            var textoOriginal =
                botaoSubmit
                    ? botaoSubmit.textContent
                    : "Simular Financiamento";

            if (botaoSubmit) {

                botaoSubmit.disabled =
                    true;

                botaoSubmit.textContent =
                    "Calculando simulação...";
            }

            try {

                var response =
                    await fetch(
                        "/simular",
                        {
                            method: "POST",

                            headers: {
                                "Content-Type":
                                    "application/json",

                                "Accept":
                                    "application/json"
                            },

                            body:
                                JSON.stringify(
                                    payload
                                )
                        }
                    );

                var dados;

                try {

                    dados =
                        await response.json();

                } catch (erroJSON) {

                    throw new Error(
                        "O servidor não retornou uma resposta JSON válida."
                    );
                }

                if (
                    !response.ok ||
                    dados.sucesso !== true
                ) {

                    var erros =
                        Array.isArray(
                            dados.erros
                        )
                            ? dados.erros
                            : [
                                "Não foi possível realizar a simulação."
                            ];

                    throw new Error(
                        erros.join(" ")
                    );
                }

                var cliente =
                    dados.cliente || {};

                var financiamento =
                    dados.financiamento || {};

                var enquadramento =
                    dados.enquadramento || {};

                var nomeResultado =
                    dados.nome ||
                    cliente.nome ||
                    nome;

                var cpfResultado =
                    dados.cpf ||
                    cliente.cpf ||
                    cpf ||
                    "Não informado";

                var dataNascimentoResultado =
                    dados.data_nascimento ||
                    cliente.data_nascimento ||
                    dataNascimentoCampo ||
                    dataNascimento;

                var idade =
                    cliente.idade;

                if (
                    idade === undefined ||
                    idade === null
                ) {
                    idade =
                        "Não informado";
                }

                var rendaFamiliar =
                    Number(
                        cliente.renda_familiar
                    );

                if (
                    !Number.isFinite(
                        rendaFamiliar
                    )
                ) {
                    rendaFamiliar =
                        renda;
                }

                var rendaPerCapita =
                    Number(
                        cliente.renda_per_capita
                    );

                if (
                    !Number.isFinite(
                        rendaPerCapita
                    )
                ) {
                    rendaPerCapita =
                        renda /
                        quantidadePessoas;
                }

                var faixa =
                    cliente.faixa_de_renda ||
                    enquadramento.faixa_de_renda ||
                    "Não informado";

                var valorFinanciado =
                    Number(
                        financiamento
                            .valor_estimado_financiamento
                    );

                if (
                    !Number.isFinite(
                        valorFinanciado
                    )
                ) {
                    valorFinanciado = 0;
                }

                var percentualFinanciamento =
                    Number(
                        financiamento
                            .percentual_financiamento
                    );

                if (
                    !Number.isFinite(
                        percentualFinanciamento
                    )
                ) {
                    percentualFinanciamento =
                        Number(
                            financiamento
                                .cota_estimada_percentual
                        );
                }

                if (
                    !Number.isFinite(
                        percentualFinanciamento
                    ) &&
                    valorImovel > 0
                ) {
                    percentualFinanciamento =
                        (
                            valorFinanciado /
                            valorImovel
                        ) *
                        100;
                }

                if (
                    Number.isFinite(
                        percentualFinanciamento
                    ) &&
                    percentualFinanciamento > 0 &&
                    percentualFinanciamento <= 1
                ) {
                    percentualFinanciamento *=
                        100;
                }

                var taxaNominal =
                    Number(
                        financiamento
                            .taxa_juros_nominal
                    );

                if (
                    !Number.isFinite(
                        taxaNominal
                    )
                ) {
                    taxaNominal =
                        Number(
                            financiamento
                                .taxa_juros
                        );
                }

                if (
                    !Number.isFinite(
                        taxaNominal
                    )
                ) {
                    taxaNominal = 0;
                }

                var indexador =
                    financiamento.indexador ||
                    "TR";

                var sistema =
                    financiamento
                        .sistema_amortizacao ||
                    sistemaAmortizacao;

                var prazo =
                    Number(
                        financiamento.prazo_meses
                    ) || 0;

                var parcela =
                    Number(
                        financiamento.parcela_estimada
                    ) || 0;

                var subsidio =
                    Number(
                        financiamento.subsidio_estimado
                    ) || 0;

                var entrada =
                    Number(
                        financiamento.entrada_estimada
                    ) || 0;

                var comprometimento =
                    Number(
                        financiamento
                            .comprometimento_atual
                    ) || 0;

                var modalidade =
                    financiamento.modalidade ||
                    financiamento.linha_credito ||
                    enquadramento.modalidade ||
                    linhaCredito;

                if (resultadoDiv) {

                    var html = "";

                    html +=
                        '<div class="resultado-simulacao">';

                    html +=
                        "<h3>" +
                        "Resultado da Simulação" +
                        "</h3>";

                    html +=
                        "<p>" +
                        "<strong>Nome:</strong> " +
                        escaparHTML(
                            nomeResultado
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>CPF:</strong> " +
                        escaparHTML(
                            cpfResultado
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Data de nascimento:</strong> " +
                        escaparHTML(
                            formatarDataApresentacao(
                                dataNascimentoResultado
                            )
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Idade:</strong> " +
                        escaparHTML(
                            idade
                        ) +
                        " anos" +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Renda Bruta Familiar:</strong> R$ " +
                        formatarMoeda(
                            rendaFamiliar
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Renda Per Capita:</strong> R$ " +
                        formatarMoeda(
                            rendaPerCapita
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Quantidade de Pessoas:</strong> " +
                        quantidadePessoas +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Enquadramento:</strong> " +
                        escaparHTML(
                            faixa
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Possui Imóvel:</strong> " +
                        (
                            possuiImovel === "sim"
                                ? "Sim"
                                : "Não"
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Linha de Crédito:</strong> " +
                        escaparHTML(
                            linhaCredito
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Modalidade:</strong> " +
                        escaparHTML(
                            modalidade
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Prazo do Financiamento:</strong> " +
                        prazo +
                        " meses (" +
                        (prazo / 12).toFixed(1) +
                        " anos)" +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>Valor do Imóvel:</strong> R$ " +
                        formatarMoeda(
                            valorImovel
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Valor Estimado de Financiamento:" +
                        "</strong> R$ " +
                        formatarMoeda(
                            valorFinanciado
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Percentual de financiamento:" +
                        "</strong> " +
                        formatarPercentual(
                            percentualFinanciamento
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Taxa de financiamento:" +
                        "</strong> " +
                        formatarPercentual(
                            taxaNominal
                        ) +
                        " a.a." +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Indexador:" +
                        "</strong> " +
                        escaparHTML(
                            indexador
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Sistema de Amortização:" +
                        "</strong> " +
                        escaparHTML(
                            sistema
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Parcela Estimada:" +
                        "</strong> R$ " +
                        formatarMoeda(
                            parcela
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Subsídio Estimado:" +
                        "</strong> R$ " +
                        formatarMoeda(
                            subsidio
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Entrada Estimada:" +
                        "</strong> R$ " +
                        formatarMoeda(
                            entrada
                        ) +
                        "</p>";

                    html +=
                        "<p>" +
                        "<strong>" +
                        "Comprometimento/Renda/Parcela:" +
                        "</strong> " +
                        formatarPercentual(
                            comprometimento
                        ) +
                        "</p>";

                    html +=
                        "</div>";

                    resultadoDiv.innerHTML =
                        html;
                }

                if (botaoImprimir) {

                    botaoImprimir.style.display =
                        "block";
                }

            } catch (erro) {

                console.error(
                    "Erro na comunicação com a API:",
                    erro
                );

                if (resultadoDiv) {

                    resultadoDiv.innerHTML =
                        '<div class="resultado-erro">' +
                        "<h3>" +
                        "Não foi possível realizar a simulação" +
                        "</h3>" +
                        "<p>" +
                        escaparHTML(
                            erro.message
                        ) +
                        "</p>" +
                        "</div>";
                }

            } finally {

                if (botaoSubmit) {

                    botaoSubmit.disabled =
                        false;

                    botaoSubmit.textContent =
                        textoOriginal;
                }
            }
        }
    );


    if (btnImprimir) {

        btnImprimir.addEventListener(
            "click",
            function () {

                window.print();
            }
        );
    }

});
