import pyautogui as auto
import time
import os, sys
import pyperclip
import paramiko
import sqlite3
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox
from dotenv import load_dotenv

# -------------------------------------------
# CONFIGURAÇÃO INICIAL
# -------------------------------------------
load_dotenv()
DB_PATH = "database.db"

auto.FAILSAFE = True
auto.PAUSE = 1
DELAY_PADRAO = 2

# -------------------------------------------
# FUNÇÕES AUXILIARES DE CAMINHO
# -------------------------------------------
def resource_path(relative_path):
    """Obtém o caminho absoluto (compatível com PyInstaller)."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

IMAGENS_PATH = resource_path("imagens")

# -------------------------------------------
# BANCO DE DADOS
# -------------------------------------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS conexoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tlp_path TEXT UNIQUE,
            host TEXT,
            user TEXT,
            port INTEGER,
            remote_dir TEXT,
            password TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_conn_info(tlp_path):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT host, user, port, remote_dir, password FROM conexoes WHERE tlp_path = ?", (tlp_path,))
    result = c.fetchone()
    conn.close()
    return result

def save_conn_info(tlp_path, host, user, port, remote_dir, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT OR REPLACE INTO conexoes (tlp_path, host, user, port, remote_dir, password)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (tlp_path, host, user, port, remote_dir, password))
    conn.commit()
    conn.close()

# -------------------------------------------
# FUNÇÕES DE AUTOMAÇÃO
# -------------------------------------------
def esperar(segundos=DELAY_PADRAO):
    time.sleep(segundos)

def clicar_imagem(nome_arquivo, descricao, tentativas=3, tempo_entre=1):
    caminho_img = os.path.join(IMAGENS_PATH, nome_arquivo)
    for i in range(tentativas):
        local = auto.locateOnScreen(caminho_img, confidence=0.8)
        if local:
            auto.click(auto.center(local))
            print(f"✅ {descricao} encontrado e clicado.")
            esperar()
            return True
        else:
            print(f"⚠️ {descricao} não encontrado (tentativa {i+1}/{tentativas}).")
            esperar(tempo_entre)
    print(f"❌ Falha ao encontrar {descricao}.")
    return False

# -------------------------------------------
# GUI PARA SELECIONAR PERFIL .TLP
# -------------------------------------------
def selecionar_tlp():
    root = tk.Tk()
    root.withdraw()
    caminho = filedialog.askopenfilename(
        title="Selecione o perfil .tlp do Bitvise",
        filetypes=[("Bitvise TLP", "*.tlp")]
    )
    root.destroy()
    return caminho

# -------------------------------------------
# FLUXO PRINCIPAL
# -------------------------------------------
def main():
    init_db()

    tlp_path = selecionar_tlp()
    if not tlp_path:
        messagebox.showwarning("Aviso", "Nenhum arquivo .tlp selecionado.")
        return

    conn_info = get_conn_info(tlp_path)

    if conn_info:
        host, user, port, remote_dir, ssh_password = conn_info
        print(f"🔄 Conexão carregada do banco: {host}@{user}:{port}")
    else:
        root = tk.Tk()
        root.withdraw()
        host = simpledialog.askstring("Host", "Digite o host SSH:")
        user = simpledialog.askstring("Usuário", "Digite o usuário SSH:")
        port = simpledialog.askinteger("Porta", "Digite a porta SSH:", initialvalue=22)
        remote_dir = simpledialog.askstring("Diretório remoto", "Digite o diretório remoto:", initialvalue=f"/home/{user}/deploy")
        ssh_password = simpledialog.askstring("Senha SSH", f"Digite a senha para {user}@{host}:", show='*')
        root.destroy()

        save_conn_info(tlp_path, host, user, port, remote_dir, ssh_password)
        print("💾 Nova conexão salva no banco de dados.")

    # -------------------------------------------
    # ETAPA DE DEPLOY AUTOMÁTICO
    # -------------------------------------------
    print("Aguardando para começar (4s)...")
    esperar(4)

    clicar_imagem("google.png", "Google")
    clicar_imagem("sc.png", "Scriptcase")
    esperar(3)

    screenshot_path = os.path.join(IMAGENS_PATH, "tela_atual.png")
    auto.screenshot(screenshot_path)
    print(f"📸 Screenshot salva em: {screenshot_path}")

    clicar_imagem("deploy.png", "Botão Deploy")

    coordenadas = [
        (456, 315),
        (668, 364),
        (461, 367),
        (422, 281),
        (422, 543),
        (716, 596),
        (721, 388),
        (721, 388)
    ]

    for i, (x, y) in enumerate(coordenadas):
        auto.click(x, y)
        print(f"🖱️ Clique em ({x}, {y})")
        if i == 4:
            time.sleep(1)
            auto.press("enter")
            print("↩️ ENTER pressionado após o 5º clique.")
        esperar(4)

    # Copiar o link
    auto.click(505, 390, button='right')
    esperar(1)
    auto.press("down", presses=5)
    auto.press("enter")
    link = pyperclip.paste()
    print("🔗 Link copiado:", link)

    # -------------------------------------------
    # ETAPA SSH
    # -------------------------------------------
    script_remoto = f"""
    mkdir -p {remote_dir}
    cd {remote_dir}
    wget '{link}' -O aplicacao_deploy.zip
    unzip -o aplicacao_deploy.zip -d .
    rm aplicacao_deploy.zip
    echo "✅ Deploy concluído no servidor!"
    """

    print("🌐 Conectando via SSH...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(hostname=host, port=port, username=user, password=ssh_password)

    stdin, stdout, stderr = ssh.exec_command(script_remoto)
    for line in stdout:
        print(line.strip())
    for line in stderr:
        print("❌", line.strip())

    ssh.close()
    print("🔒 Conexão SSH finalizada.")

    auto.alert(text="Deploy remoto concluído com sucesso!", title="Deploy Finalizado", button="OK")

# -------------------------------------------
if __name__ == "__main__":
    main()
