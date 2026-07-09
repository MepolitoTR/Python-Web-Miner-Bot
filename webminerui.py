import tkinter as tk
from tkinter import messagebox # Kayıt başarılı mesajı göstermek için
import requests 
from bs4 import BeautifulSoup 
from datetime import datetime # Kayıt tarihini eklemek için

def botu_calistir():
    veri_ekrani.delete("1.0", tk.END)
    durum_etiketi.config(text="Siteye bağlanılıyor...", fg="orange")
    pencere.update()
    
    try:
        url = "https://tr.wikipedia.org"
        header = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
        cevap = requests.get(url, headers=header)
        corba = BeautifulSoup(cevap.text, "html.parser")
        
        gunun_maddesi = corba.find(id="mp-tfa").text
        
        veri_ekrani.insert(tk.END, f"Bugünün Öne Çıkan Maddesi:\n\n{gunun_maddesi.strip()}\n")
        durum_etiketi.config(text="Veri başarıyla çekildi!", fg="green")
        
    except Exception as e:
        veri_ekrani.insert(tk.END, f"Hata Oluştu:\n{str(e)}\n")
        durum_etiketi.config(text="Veri çekilemedi!", fg="red")

def veriyi_kaydet():
    # Ekrandaki metni alıyoruz
    metin = veri_ekrani.get("1.0", tk.END).strip()
    
    # Eğer ekranda veri yoksa kullanıcıyı uyaralım
    if not metin or "Hata Oluştu" in metin:
        messagebox.showwarning("Uyarı", "Önce veriyi çekmelisiniz!")
        return
        
    try:
        # Kayıt zamanını alalım
        su_an = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        dosya_adi = f"wikipedia_veri_{su_an}.txt"
        
        # Dosyayı oluşturup içine yazıyoruz
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write(f"--- KAYIT TARİHİ: {datetime.now().strftime('%d.%m.%Y %H:%M')} ---\n\n")
            dosya.write(metin)
            
        # Kullanıcıya başarı mesajı fırlatalım
        messagebox.showinfo("Başarılı", f"Veri başarıyla kaydedildi!\nDosya Adı: {dosya_adi}")
        durum_etiketi.config(text="Dosya başarıyla kaydedildi!", fg="blue")
        
    except Exception as e:
        messagebox.showerror("Hata", f"Dosya kaydedilirken hata oluştu:\n{str(e)}")

# --- Arayüz Tasarımı ---
pencere = tk.Tk()
pencere.title("WebMiner UI v1.4")
pencere.geometry("500x480") # Buton için boyutu biraz büyüttük
pencere.configure(bg="#2c3e50")

baslik = tk.Label(pencere, text="Web Veri Toplayıcı", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white")
baslik.pack(pady=10)

# Butonları yan yana koymak için küçük bir çerçeve (Frame) yapıyoruz
buton_cercevesi = tk.Frame(pencere, bg="#2c3e50")
buton_cercevesi.pack(pady=5)

calistir_butonu = tk.Button(
    buton_cercevesi, 
    text="Verileri Getir", 
    font=("Arial", 11, "bold"), 
    bg="#2ecc71", 
    fg="black", 
    highlightbackground="#2c3e50", 
    command=botu_calistir
)
calistir_butonu.pack(side=tk.LEFT, padx=10)

kaydet_butonu = tk.Button(
    buton_cercevesi, 
    text="Dosya Olarak Kaydet", 
    font=("Arial", 11, "bold"), 
    bg="#3498db", 
    fg="black", 
    highlightbackground="#2c3e50", 
    command=veriyi_kaydet
)
kaydet_butonu.pack(side=tk.LEFT, padx=10)

durum_etiketi = tk.Label(pencere, text="Bot hazır.", font=("Arial", 10), bg="#2c3e50", fg="#bdc3c7")
durum_etiketi.pack(pady=5)

veri_ekrani = tk.Text(pencere, height=12, width=55, font=("Arial", 10), bg="#34495e", fg="white", wrap=tk.WORD)
veri_ekrani.pack(pady=15)

pencere.mainloop()