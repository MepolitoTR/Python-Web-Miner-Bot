python
import customtkinter as ctk
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from tkinter import messagebox

# Tema ve Renk Ayarları (Modern Karanlık Tema)
ctk.set_appearance_mode("dark")  # Sistem temasına göre de ayarlanabilir: "system"
ctk.set_default_color_theme("blue")  # Mavi tonlarında modern tema

class WebMinerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Pencere Özellikleri
        self.title("WebMiner Pro v2.0")
        self.geometry("550x520")
        self.resizable(False, False)
        self.configure(fg_color="#1a1c23") # Arka plan rengi

        # Başlık Etiketi
        self.baslik = ctk.CTkLabel(
            self, 
            text="Web Veri Toplayıcı", 
            font=ctk.CTkFont(family="Helvetica", size=24, weight="bold"),
            text_color="#ffffff"
        )
        self.baslik.pack(pady=25)

        # Butonlar için Yan Yana Çerçeve (Frame)
        self.buton_cercevesi = ctk.CTkFrame(self, fg_color="transparent")
        self.buton_cercevesi.pack(pady=10)

        # Veri Çekme Butonu (Yeşil Modern)
        self.calistir_butonu = ctk.CTkButton(
            self.buton_cercevesi, 
            text="⚡ Verileri Getir", 
            font=ctk.CTkFont(family="Helvetica", size=13, weight="bold"),
            fg_color="#2ecc71", 
            hover_color="#27ae60",
            text_color="#ffffff",
            corner_radius=8,
            height=40,
            command=self.botu_calistir
        )
        self.calistir_butonu.grid(row=0, column=0, padx=12)

        # Dosya Kaydetme Butonu (Mavi Modern)
        self.kaydet_butonu = ctk.CTkButton(
            self.buton_cercevesi, 
            text="💾 Dosya Olarak Kaydet", 
            font=ctk.CTkFont(family="Helvetica", size=13, weight="bold"),
            fg_color="#3498db", 
            hover_color="#2980b9",
            text_color="#ffffff",
            corner_radius=8,
            height=40,
            command=self.veriyi_kaydet
        )
        self.kaydet_butonu.grid(row=0, column=1, padx=12)

        # Durum Bilgisi Etiketi
        self.durum_etiketi = ctk.CTkLabel(
            self, 
            text="Sistem Hazır", 
            font=ctk.CTkFont(family="Helvetica", size=12),
            text_color="#95a5a6"
        )
        self.durum_etiketi.pack(pady=10)

        # Metin Gösterim Alanı (Yumuşatılmış Köşeli Modern Kutu)
        self.veri_ekrani = ctk.CTkTextbox(
            self, 
            width=480, 
            height=280, 
            font=ctk.CTkFont(family="Arial", size=13),
            fg_color="#242b35",
            text_color="#eceff1",
            corner_radius=12,
            border_width=1,
            border_color="#34495e"
        )
        self.veri_ekrani.pack(pady=15)

    def botu_calistir(self):
        self.veri_ekrani.delete("1.0", "end")
        self.durum_etiketi.configure(text="Siteye bağlanılıyor...", text_color="#f1c40f")
        self.update()
        
        try:
            url = "https://tr.wikipedia.org"
            header = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
            cevap = requests.get(url, headers=header)
            corba = BeautifulSoup(cevap.text, "html.parser")
            
            gunun_maddesi = corba.find(id="mp-tfa").text
            
            self.veri_ekrani.insert("end", f"Bugünün Öne Çıkan Maddesi:\n\n{gunun_maddesi.strip()}\n")
            self.durum_etiketi.configure(text="Veri başarıyla çekildi!", text_color="#2ecc71")
            
        except Exception as e:
            self.veri_ekrani.insert("end", f"Hata Oluştu:\n{str(e)}\n")
            self.durum_etiketi.configure(text="Veri çekilemedi!", text_color="#e74c3c")

    def veriyi_kaydet(self):
        metin = self.veri_ekrani.get("1.0", "end").strip()
        
        if not metin or "Hata Oluştu" in metin:
            messagebox.showwarning("Uyarı", "Önce veriyi çekmelisiniz!")
            return
            
        try:
            su_an = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            dosya_adi = f"wikipedia_veri_{su_an}.txt"
            
            with open(dosya_adi, "w", encoding="utf-8") as dosya:
                dosya.write(f"--- KAYIT TARİHİ: {datetime.now().strftime('%d.%m.%Y %H:%M')} ---\n\n")
                dosya.write(metin)
                
            messagebox.showinfo("Başarılı", f"Veri başarıyla kaydedildi!\nDosya Adı: {dosya_adi}")
            self.durum_etiketi.configure(text="Dosya başarıyla kaydedildi!", text_color="#3498db")
            
        except Exception as e:
            messagebox.showerror("Hata", f"Dosya kaydedilirken hata oluştu:\n{str(e)}")

if __name__ == "__main__":
    app = WebMinerApp()
    app.mainloop()
