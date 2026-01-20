#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Installer for X-Guardian Brain
import os
import sys

# Renkler
G = '\033[1;32m'
C = '\033[1;36m'
Y = '\033[1;33m'
W = '\033[1;37m'
RESET = '\033[0m'

# Hedef dosya yolu (Otomatik Bulur)
HOME_DIR = os.path.expanduser("~")
DESTINATION = os.path.join(HOME_DIR, ".xguardian", "brain.py")

def install_brain():
    print(f"{C}[*] X-Guardian: GPT-4 Beyni Sisteme Enjekte Ediliyor...{RESET}")
    
    # --- ASIL TOOL KODU BAŞLANGICI ---
    brain_code = r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2026 CREATEXSW. All rights reserved.
# This code is proprietary. Unauthorized distribution is prohibited.

import sys
import subprocess
import os
import time

# Kütüphane Kontrolü
try:
    import g4f
    from rich.console import Console
    from rich.panel import Panel
    from rich.markdown import Markdown
    from rich.progress import Progress, SpinnerColumn, TextColumn
except ImportError:
    print("Gerekli kütüphaneler eksik! Lütfen 'setup.py' dosyasını tekrar çalıştır.")
    sys.exit()

# --- AYARLAR ---
TOOL_NAME = "X-GUARDIAN"
DEVELOPER = "CREATEXSW"
VERSION = "3.0 (Final)"

# G4F Loglarını Kapat
g4f.debug.logging = False

console = Console()

def ask_ai(command, error_msg):
    """
    Hatayı GPT-4 üzerinden analiz eder.
    """
    prompt = f"""
    Ben bir siber güvenlik uzmanı adayıyım. Terminalimde şu komutu çalıştırırken hata aldım.
    
    KOMUT: {command}
    HATA LOGU:
    {error_msg}
    
    Lütfen bana bir usta gibi:
    1. Bu hatanın nedenini kısaca Türkçe açıkla.
    2. Çözüm için yazmam gereken komutu (varsa) kod bloğu içinde ver.
    3. Cevabın kısa, net ve profesyonel olsun.
    """
    try:
        # GPT-4 Kullanımı
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[{"role": "user", "content": prompt}],
        )
        
        if not response:
            return "Yapay Zeka sunucusu yoğun. Lütfen tekrar dene."
            
        return str(response)

    except Exception as e:
        return f"AI Bağlantı Hatası: {e}\n\nİpucu: İnternet bağlantını kontrol et veya 'pip install -U g4f' komutuyla kütüphaneyi güncelle."

def main():
    # Shell Hook'tan gelen komutu al
    if len(sys.argv) < 2:
        sys.exit()

    failed_command = sys.argv[1]
    
    # Loop koruması: Hatalı komut xguardian ise çalışma
    if not failed_command or "xguardian" in failed_command:
        sys.exit()

    # --- HATA ALGILANDI ARAYÜZÜ ---
    console.print(f"\n[bold red]╔══ [X-GUARDIAN DETECTED] ═════════════════════════════════════════════╗[/bold red]")
    console.print(f"[bold red]║[/bold red] [bold white]Hatalı Komut:[/bold white] [yellow]{failed_command}[/yellow]")
    console.print(f"[bold red]║[/bold red] [dim]Sistem bir hata kodu döndürdü. GPT-4 Analiz etsin mi?[/dim]")
    
    # Kullanıcıdan onay al
    choice = console.input(f"[bold red]╚══[/bold red] [bold cyan]Çözüm İçin (E/h) > [/bold cyan]")

    if choice.lower() == 'h':
        # Satırı temizle ve çık
        print("\033[F\033[K", end="")
        sys.exit()

    # --- LOG TOPLAMA SÜRECİ ---
    error_output = ""
    
    with Progress(
        SpinnerColumn(style="bold red"),
        TextColumn("[bold yellow]Hata logları ve sistem durumu taranıyor...[/bold yellow]"),
        transient=True
    ) as progress:
        task1 = progress.add_task("waiting", total=None)
        
        try:
            # Komutu tekrar çalıştırıp stderr (hata) çıktısını yakala
            process = subprocess.Popen(failed_command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            stdout, stderr = process.communicate()
            
            error_output = stderr.decode('utf-8', errors='ignore')
            if not error_output.strip():
                # Bazen hatalar stdout'a basılır
                error_output = stdout.decode('utf-8', errors='ignore')
                
            if not error_output.strip():
                error_output = "Net bir hata mesajı yok, sadece çıkış kodu (Exit Code) hatalı."
                
        except Exception as e:
            error_output = str(e)

    # --- YAPAY ZEKA SÜRECİ ---
    solution = ""
    with Progress(
        SpinnerColumn(style="bold cyan"),
        TextColumn("[bold green]X-Guardian: GPT-4 Çözüm Arıyor...[/bold green]"),
        transient=True
    ) as progress:
        task2 = progress.add_task("ai", total=None)
        solution = ask_ai(failed_command, error_output)

    # --- SONUÇ EKRANI ---
    console.print(Panel(
        Markdown(solution),
        title=f"[bold green]✔ GPT-4 ÇÖZÜMÜ ({DEVELOPER})[/bold green]",
        border_style="green",
        subtitle=f"[dim]{TOOL_NAME} v{VERSION} | Private Tool[/dim]"
    ))

if __name__ == "__main__":
    main()
''' 
    # --- ASIL TOOL KODU BİTİŞİ ---

    # Dosyayı Hedef Dizine Yazma
    directory = os.path.dirname(DESTINATION)
    if not os.path.exists(directory):
        os.makedirs(directory)

    with open(DESTINATION, "w") as f:
        f.write(brain_code)
    
    # Çalıştırma izni ver (Linux/Termux için önemli)
    os.chmod(DESTINATION, 0o777)

    print(f"{G}[BAŞARILI] GPT-4 Beyni Sisteme Yüklendi!{RESET}")
    print(f"{C}Konum: {DESTINATION}{RESET}")
    print(f"\n{Y}[!] KURULUM TAMAMLANDI. Lütfen şimdi terminali kapatıp yeniden açın.{RESET}")

if __name__ == "__main__":
    install_brain()
