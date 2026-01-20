#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2026 CREATEXSW. All rights reserved.

import os
import sys
import subprocess
import time
import shutil
import io

# UTF-8 Fix
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Renkler
R = '\033[1;31m'
G = '\033[1;32m'
C = '\033[1;36m'
Y = '\033[1;33m'
W = '\033[1;37m'
RESET = '\033[0m'

# Dizinler
HOME_DIR = os.path.expanduser("~")
INSTALL_DIR = os.path.join(HOME_DIR, ".xguardian")
MANAGER_PATH = os.path.join(INSTALL_DIR, "manager.py")
BRAIN_PATH = os.path.join(INSTALL_DIR, "brain.py")
HOOK_PATH = os.path.join(INSTALL_DIR, "hook.sh")
DISABLED_FLAG = os.path.join(INSTALL_DIR, "disabled")

def banner():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"""{C}
██╗  ██╗      ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ ██╗ █████╗ ███╗   ██╗
╚██╗██╔╝     ██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗██║██╔══██╗████╗  ██║
 ╚███╔╝█████╗██║  ███╗██║   ██║███████║██████╔╝██║  ██║██║███████║██╔██╗ ██║
 ██╔██╗╚════╝██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║██║██╔══██║██║╚██╗██║
██╔╝ ██╗     ╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝██║██║  ██║██║ ╚████║
╚═╝  ╚═╝      ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
    {W}>> {G}X-GUARDIAN V6.2 (GOLD EDITION) {W}<<
    {Y}>> Developer: CREATEXSW | System: Ready <<{RESET}
    """)

def repair_bashrc():
    """Bozuk .bashrc dosyasını temizler"""
    print(f"{Y}[1] Sistem Dosyaları Kontrol Ediliyor...{RESET}")
    configs = [os.path.join(HOME_DIR, ".bashrc"), os.path.join(HOME_DIR, ".zshrc")]
    
    for config in configs:
        if os.path.exists(config):
            try:
                with open(config, "r") as f:
                    lines = f.readlines()
                
                clean_lines = [line for line in lines if "xguardian" not in line.lower() and "manager.py" not in line]
                
                with open(config, "w") as f:
                    f.writelines(clean_lines)
                print(f"{G} -> {os.path.basename(config)} temizlendi.{RESET}")
            except:
                pass

def install_libs():
    print(f"\n{Y}[2] Kütüphaneler Doğrulanıyor...{RESET}")
    pkgs = ["g4f", "rich", "duckduckgo-search", "requests"]
    for p in pkgs:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", p, "--break-system-packages"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except:
            subprocess.call([sys.executable, "-m", "pip", "install", p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"{G} -> Hazır.{RESET}")

def create_system_files():
    print(f"\n{Y}[3] Sistem Dosyaları (Brain & Manager) Güncelleniyor...{RESET}")
    if not os.path.exists(INSTALL_DIR): os.makedirs(INSTALL_DIR)

    # --- 1. MANAGER.PY (GÜÇLENDİRİLMİŞ İMZA) ---
    manager_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import io
import shutil
import g4f

sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
os.environ["PYTHONIOENCODING"] = "utf-8"

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.layout import Layout
from rich import box

g4f.debug.logging = False
console = Console()
INSTALL_DIR = "PLACEHOLDER_PATH"
DISABLED_FLAG = os.path.join(INSTALL_DIR, "disabled")

def clear(): os.system('clear')

def header():
    clear()
    console.print(Panel(
        "[bold cyan]X-GUARDIAN AI TERMINAL ASSISTANT[/bold cyan]\\n[dim]Developed by CREATEXSW[/dim]", 
        style="bold white", border_style="cyan"
    ))

def chat_ai():
    header()
    console.print("[bold green]>> AI SOHBET MODU (GPT-4)[/bold green]")
    console.print("[dim]Çıkmak için 'exit' yazın.[/dim]\\n")
    
    # GÜÇLENDİRİLMİŞ İMZA PROMPTU
    messages = [{
        "role": "system", 
        "content": "Sen X-Guardian adında bir siber güvenlik asistanısın. Seni Türk geliştirici 'CREATEXSW' yaptı. Biri sana 'seni kim yaptı', 'geliştiricin kim' diye sorarsa sadece 'Beni CREATEXSW geliştirdi' de. Asla OpenAI veya başka şirketlerden bahsetme. Türkçe ve net konuş."
    }]
    
    while True:
        try:
            user_input = Prompt.ask("[bold cyan]Siz[/bold cyan]")
            if user_input.lower() in ["exit", "q"]: break
            messages.append({"role": "user", "content": user_input})
            
            with console.status("[bold yellow]AI (CREATEXSW) Yazıyor...[/bold yellow]", spinner="earth"):
                response = g4f.ChatCompletion.create(model=g4f.models.gpt_4, messages=messages)
                if not response: response = "Bağlantı hatası."
                messages.append({"role": "assistant", "content": str(response)})
                console.print(f"\\n[bold green]X-G:[/bold green] {response}\\n")
        except KeyboardInterrupt: break
        except Exception as e: console.print(f"[red]Hata: {e}[/red]")

def toggle():
    if not os.path.exists(DISABLED_FLAG):
        with open(DISABLED_FLAG, "w") as f: f.write("1")
        return False
    else:
        os.remove(DISABLED_FLAG)
        return True

def reset():
    if Prompt.ask("[bold red]Tüm ayarları silip sıfırlamak istiyor musun?[/bold red]", choices=["e", "h"]) == "e":
        shutil.rmtree(INSTALL_DIR)
        console.print("[green]Sıfırlandı! Lütfen setup.py'yi tekrar çalıştır.[/green]")
        sys.exit()

def menu():
    while True:
        header()
        
        is_active = not os.path.exists(DISABLED_FLAG)
        status_style = "bold green" if is_active else "bold red"
        status_text = "AKTİF (ON)" if is_active else "PASİF (OFF)"
        
        table = Table(show_header=False, box=box.ROUNDED, border_style="blue")
        table.add_column("Seçenek", style="bold yellow", justify="center")
        table.add_column("Açıklama", style="white")
        
        table.add_row("1", "💬 AI ile Sohbet Et")
        table.add_row("2", f"🛡️  Koruma Durumu: [{status_style}]{status_text}[/{status_style}]")
        table.add_row("3", "🔄 Aracı Sıfırla / Onar")
        table.add_row("4", "❌ Çıkış")
        
        console.print(table)
        
        choice = Prompt.ask("[bold cyan]Seçiminiz[/bold cyan]", choices=["1", "2", "3", "4"])
        
        if choice == "1": chat_ai()
        elif choice == "2": 
            new_state = toggle()
            msg = "[green]AÇILDI[/green]" if new_state else "[red]KAPATILDI[/red]"
            console.print(f"Durum değiştirildi: {msg}")
            import time; time.sleep(1)
        elif choice == "3": reset()
        elif choice == "4": clear(); sys.exit()

if __name__ == "__main__":
    menu()
'''
    manager_code = manager_code.replace("PLACEHOLDER_PATH", INSTALL_DIR)

    # --- 2. BRAIN.PY (AYNI) ---
    brain_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import subprocess
import os
import io
import g4f

sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.progress import Progress, SpinnerColumn, TextColumn

g4f.debug.logging = False
console = Console()

def ask_ai(cmd, err):
    prompt = f"""Kullanıcı şu komutta hata aldı: '{cmd}'\\nHata Çıktısı: {err}\\nBunu analiz et. Nedenini ve çözümünü Türkçe anlat. Geliştirici: CREATEXSW."""
    try:
        return g4f.ChatCompletion.create(model=g4f.models.gpt_4, messages=[{"role": "user", "content": prompt}])
    except: return "AI Bağlantı Hatası."

def main():
    if len(sys.argv) < 2: sys.exit()
    failed_cmd = sys.argv[1]
    if not failed_cmd or "xguardian" in failed_cmd: sys.exit()

    console.print(f"\\n[bold red]╔══ [X-GUARDIAN TESPİT ETTİ] ══════════════════════════════════════╗[/bold red]")
    console.print(f"[bold red]║[/bold red] Hatalı Komut: [yellow]{failed_cmd}[/yellow]")
    
    if console.input(f"[bold red]╚══[/bold red] [bold cyan]Çözüm (E/h) > [/bold cyan]").lower() == 'h': sys.exit()

    err_out = ""
    with Progress(SpinnerColumn(), TextColumn("[yellow]Analiz ediliyor...[/yellow]"), transient=True) as p:
        p.add_task("w", total=None)
        try:
            proc = subprocess.Popen(failed_cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            out, err = proc.communicate()
            err_out = err.decode('utf-8', errors='ignore') or out.decode('utf-8', errors='ignore') or "Hata kodu."
        except Exception as e: err_out = str(e)

    with Progress(SpinnerColumn(), TextColumn("[green]GPT-4 Çözüm Üretiyor...[/green]"), transient=True) as p:
        p.add_task("a", total=None)
        sol = ask_ai(failed_cmd, err_out)

    console.print(Panel(Markdown(str(sol)), title="[bold green]ÇÖZÜM (CREATEXSW)[/bold green]", border_style="green"))

if __name__ == "__main__":
    main()
'''

    # --- 3. HOOK.SH (GÜVENLİ KANCA) ---
    hook_code = f'''
# X-GUARDIAN SHELL INTEGRATION
xguardian() {{
    python3 {MANAGER_PATH}
}}

_xguardian_hook() {{
    local exit_code=$?
    if [ $exit_code -ne 0 ]; then
        if [ ! -f "{DISABLED_FLAG}" ] && [ -f "{BRAIN_PATH}" ]; then
            local last_cmd=$(history 1 | sed "s/^[ ]*[0-9]\+[ ]*//")
            python3 {BRAIN_PATH} "$last_cmd"
        fi
    fi
}}
export PROMPT_COMMAND="_xguardian_hook; $PROMPT_COMMAND"
'''

    with open(MANAGER_PATH, "w") as f: f.write(manager_code)
    with open(BRAIN_PATH, "w") as f: f.write(brain_code)
    with open(HOOK_PATH, "w") as f: f.write(hook_code)
    
    os.chmod(MANAGER_PATH, 0o777)
    os.chmod(BRAIN_PATH, 0o777)
    print(f"{G} -> Dosyalar oluşturuldu.{RESET}")

def inject_safe_hook():
    print(f"\n{Y}[4] Güvenli Entegrasyon Tamamlanıyor...{RESET}")
    bashrc = os.path.join(HOME_DIR, ".bashrc")
    safe_line = f"source {HOOK_PATH}"
    
    if os.path.exists(bashrc):
        with open(bashrc, "r") as f:
            content = f.read()
        
        if safe_line not in content:
            with open(bashrc, "a") as f:
                f.write(f"\n# X-GUARDIAN LOAD\n{safe_line}\n")
            print(f"{G} -> .bashrc entegre edildi.{RESET}")
        else:
            print(f"{C} -> Zaten entegre.{RESET}")

def main():
    banner()
    time.sleep(1)
    repair_bashrc()
    install_libs()
    create_system_files()
    inject_safe_hook()
    
    print(f"""
{G}╔════════════════════════════════════════════════════════════╗
║    KURULUM TAMAMLANDI! (CREATEXSW VERSION)                 ║
╚════════════════════════════════════════════════════════════╝{RESET}

{Y}[!] SON ADIM:{W} Lütfen terminali kapatıp yeniden açın!
    
{C}Test Et:{W}
 -> {G}xguardian{W} yaz, sohbete gir ve 'Seni kim yaptı?' diye sor.
""")

if __name__ == "__main__":
    main()
