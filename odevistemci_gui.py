import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox
import os


ALFABE_BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
ALFABE_KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"


def sifrele(mesaj, anahtar):
    sifreli = ""
    for harf in mesaj:
        if harf in ALFABE_BUYUK:
            indeks = ALFABE_BUYUK.index(harf)
            yeni_indeks = (indeks + anahtar) % 29
            sifreli += ALFABE_BUYUK[yeni_indeks]
        elif harf in ALFABE_KUCUK:
            indeks = ALFABE_KUCUK.index(harf)
            yeni_indeks = (indeks + anahtar) % 29
            sifreli += ALFABE_KUCUK[yeni_indeks]
        else:
            sifreli += harf
    return sifreli


def coz(sifreli_mesaj, anahtar):
    return sifrele(sifreli_mesaj, -anahtar)


ANAHTAR = 3
HOST = '127.0.0.1'
PORT = 12345


class IstemciGUI:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Sifreli Mesajlasma - ISTEMCI")
        self.pencere.geometry("600x550")
        self.pencere.configure(bg="#2c3e50")
        self.istemci = None

        baslik = tk.Label(
            pencere,
            text="ISTEMCI",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        baslik.pack(pady=10)

        self.durum = tk.Label(
            pencere,
            text="Baglaniliyor...",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#f39c12"
        )
        self.durum.pack()

        self.sohbet = scrolledtext.ScrolledText(
            pencere,
            width=70,
            height=20,
            font=("Consolas", 10),
            bg="#34495e",
            fg="#ecf0f1",
            state="disabled"
        )
        self.sohbet.pack(padx=10, pady=10)

        self.sohbet.tag_config("ben", foreground="#3498db")
        self.sohbet.tag_config("arkadas", foreground="#2ecc71")
        self.sohbet.tag_config("sifreli", foreground="#e74c3c", font=("Consolas", 9, "italic"))
        self.sohbet.tag_config("sistem", foreground="#f39c12")

        giris_cerceve = tk.Frame(pencere, bg="#2c3e50")
        giris_cerceve.pack(pady=5)

        self.mesaj_kutusu = tk.Entry(
            giris_cerceve,
            width=50,
            font=("Arial", 11),
            bg="#ecf0f1"
        )
        self.mesaj_kutusu.pack(side="left", padx=5)
        self.mesaj_kutusu.bind("<Return>", self.mesaj_gonder_olay)

        self.gonder_btn = tk.Button(
            giris_cerceve,
            text="Gonder",
            command=self.mesaj_gonder,
            font=("Arial", 10, "bold"),
            bg="#3498db",
            fg="white",
            state="disabled"
        )
        self.gonder_btn.pack(side="left")

        self.pencere.protocol("WM_DELETE_WINDOW", self.kapat)

        threading.Thread(target=self.istemci_baslat, daemon=True).start()

    def yazi_ekle(self, metin, tag=None):
        self.sohbet.configure(state="normal")
        if tag:
            self.sohbet.insert(tk.END, metin + "\n", tag)
        else:
            self.sohbet.insert(tk.END, metin + "\n")
        self.sohbet.see(tk.END)
        self.sohbet.configure(state="disabled")

    def istemci_baslat(self):
        self.istemci = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.yazi_ekle(f"{HOST}:{PORT} adresine baglaniliyor...", "sistem")
            self.istemci.connect((HOST, PORT))
            self.durum.config(text="Baglandi", fg="#2ecc71")
            self.yazi_ekle("Sunucuya baglandiniz!\n", "sistem")
            self.gonder_btn.config(state="normal")
            self.mesaj_kutusu.focus()

            self.mesaj_dinle()
        except ConnectionRefusedError:
            self.yazi_ekle("Sunucuya baglanilamadi! Once sunucuyu baslatın.", "sistem")
            self.durum.config(text="Baglanti basarisiz", fg="#e74c3c")
        except Exception as e:
            self.yazi_ekle(f"Hata: {e}", "sistem")

    def mesaj_dinle(self):
        while True:
            try:
                veri = self.istemci.recv(1024).decode('utf-8')
                if not veri:
                    self.yazi_ekle("Arkadasiniz sohbetten ayrildi!", "sistem")
                    self.durum.config(text="Baglanti koptu", fg="#e74c3c")
                    break
                cozulmus = coz(veri, ANAHTAR)
                self.yazi_ekle(f"Arkadas (sifreli): {veri}", "sifreli")
                self.yazi_ekle(f"Arkadas: {cozulmus}\n", "arkadas")
            except:
                break

    def mesaj_gonder_olay(self, olay):
        self.mesaj_gonder()

    def mesaj_gonder(self):
        mesaj = self.mesaj_kutusu.get().strip()
        if not mesaj or not self.istemci:
            return
        try:
            sifreli = sifrele(mesaj, ANAHTAR)
            self.istemci.send(sifreli.encode('utf-8'))
            self.yazi_ekle(f"Sen (sifreli): {sifreli}", "sifreli")
            self.yazi_ekle(f"Sen: {mesaj}\n", "ben")
            self.mesaj_kutusu.delete(0, tk.END)
        except Exception as e:
            self.yazi_ekle(f"Gonderilemedi: {e}", "sistem")

    def kapat(self):
        if messagebox.askokcancel("Cikis", "Programdan cikmak istediginize emin misiniz?"):
            try:
                if self.istemci:
                    self.istemci.close()
            except:
                pass
            self.pencere.destroy()
            os._exit(0)


if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = IstemciGUI(pencere)
    pencere.mainloop()