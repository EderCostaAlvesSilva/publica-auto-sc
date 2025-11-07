# 🚀 **PublicaAuto — Automação de Deploy via Scriptcase**

> 🧠 Ferramenta em **Python** para automatizar o **deploy de aplicações do Scriptcase** e envio via **SSH (Bitvise)**.  
> Cria um fluxo completo: abrir navegador → gerar deploy → enviar via SSH → finalizar automaticamente.

---

## 🧩 **Principais Recursos**

✅ Automação visual com `PyAutoGUI`  
✅ Captura de link de deploy via `pyperclip`  
✅ Upload automático via `Paramiko (SSH)`  
✅ Armazenamento local seguro com `SQLite`  
✅ Interface GUI com `Tkinter`  
✅ Empacotamento completo em `.exe` via `PyInstaller`

---

## 🧠 **Visão Geral do Processo**

1. Seleciona o **arquivo .TLP** (perfil Bitvise)  
2. Lê automaticamente `host`, `usuário` e `porta`  
3. Abre navegador e acessa **Scriptcase**  
4. Gera e copia o **link de deploy**  
5. Conecta ao servidor remoto via SSH  
6. Faz upload e extração do pacote  
7. Exibe mensagem de sucesso ✅

---

## ⚙️ **Instalação e Requisitos**

> 🔧 Recomendado: **Python 3.10+** e ambiente virtual.

### 1️⃣ Clone o repositório:

```bash
git clone https://github.com/seuusuario/PublicaAuto.git
cd PublicaAuto
```

### 2️⃣ Crie o ambiente virtual:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Instale as dependências:

```bash
pip install pyautogui pyperclip paramiko python-dotenv tk
```

## 📁 Estrutura do Projeto

```
PublicaAuto/
│
├── app.py # Código principal da automação
├── imagens/ # Imagens de referência para o PyAutoGUI
│ ├── google.png
│ ├── sc.png
│ └── deploy.png
│
├── database.db # Criado automaticamente (armazenamento local)
├── .env # Variáveis opcionais (configurações)
│
└── build.bat # Script para gerar o executável
```

## 🧰 Como Executar (Modo Desenvolvimento)

```bash
python app.py
```

Durante a execução:  
- Selecione o arquivo .tlp (perfil SSH Bitvise)  
- Informe (ou recupere) os dados do servidor  
- O sistema automatiza o processo de deploy e upload 🎯

## 🖼️ Ajustando as Imagens

O PyAutoGUI depende de imagens exatas da sua tela.  
Pequenas diferenças de tema, zoom, idioma ou resolução podem impedir o reconhecimento.

🔍 Dicas:

| Situação | Solução |
|----------|---------|
| Tema escuro/claro diferente | Tire novas screenshots |
| Mudou o navegador (Firefox, Edge) | Capture novamente google.png, sc.png, deploy.png |
| Resolução ou zoom alterado | Ajuste confidence=0.8 → confidence=0.7 no código |

Para criar novas imagens:  
- Tire print (Print Screen)  
- Recorte o botão/ícone  
- Salve em imagens/ com o mesmo nome

## 🪟 Gerar Executável (.exe)

Use o PyInstaller com o comando:

```bash
pyinstaller --onefile --noconsole --name "PublicaAuto" --add-data "imagens;imagens" app.py
```

Ou simplesmente execute o script pronto (build.bat):

```bat
@echo off
echo ==== GERANDO EXECUTAVEL PUBLICAAUTO ====
if not exist imagens (
    echo [ERRO] Pasta "imagens" nao encontrada.
    pause
    exit /b
)
if not exist database.db (
    echo Criando arquivo database.db vazio...
    type nul > database.db
)
pyinstaller --onefile --noconsole --name "PublicaAuto" --add-data "imagens;imagens" --add-data "database.db;." app.py
pause
```

📦 O executável final ficará em:

```
dist/PublicaAuto.exe
```

## 🧱 Personalizações Possíveis

| Configuração | Onde alterar | Descrição |
|--------------|--------------|-----------|
| Coordenadas de cliques | Lista coordenadas = [...] no código | Ajuste conforme posição real dos botões |
| Tempo entre ações | Variável DELAY_PADRAO | Aumente se o PC for mais lento |
| Diretório remoto | Perguntado e salvo no SQLite | Pode variar por ambiente (homologação, produção) |
| Arquivo .TLP | Selecionado via GUI | Define host, user e porta |

## 🧰 Banco de Dados (SQLite)

O arquivo database.db guarda:  
- Host / usuário / diretório destino  
- Histórico de conexões  

Assim, ao rodar novamente, o app já sugere os dados anteriores 💾

## 🔐 Segurança

⚠️ A senha SSH é armazenada localmente no SQLite (criptografia simples).  
Recomenda-se:  
- Usar chaves SSH em vez de senhas  
- Não subir database.db para o GitHub  
- Usar o .env para credenciais temporárias

## 🧩 Erros Comuns e Soluções

| Erro | Causa | Solução |
|------|-------|---------|
| ImageNotFoundException | Imagem não encontrada na tela | Capture novamente |
| ParseError: not well-formed (invalid token) | .tlp inválido ou editado | Escolha outro arquivo ou insira manualmente |
| Permission denied (SSH) | Senha incorreta ou firewall | Verifique credenciais e porta |
| Could not locate image | Layout mudou | Ajuste confidence para 0.7 |

## 🔄 Fluxo Completo

```mermaid
graph TD;
    A[Seleciona .TLP] --> B[Busca/Grava credenciais no banco]
    B --> C[Acessa navegador e Scriptcase]
    C --> D[Gera link de deploy]
    D --> E[Conecta via SSH]
    E --> F[Faz upload e extrai deploy]
    F --> G[Exibe sucesso ✅]
```
