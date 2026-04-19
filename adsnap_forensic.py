import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import threading
import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

class ScreenshotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Reklam Kütüphanesi Ekran Görüntüleyici")
        self.root.geometry("900x700")

        # Değişkenler
        self.file_path = ""
        self.is_running = False

        # --- Arayüz Elemanları ---
        
        # Dosya Seçme Bölümü
        self.top_frame = tk.Frame(root, pady=10)
        self.top_frame.pack(side=tk.TOP, fill=tk.X)

        self.btn_select = tk.Button(self.top_frame, text="TXT Dosyası Seç (yeni 3.txt)", command=self.select_file)
        self.btn_select.pack(side=tk.LEFT, padx=10)

        self.lbl_status = tk.Label(self.top_frame, text="Hazır", fg="blue")
        self.lbl_status.pack(side=tk.LEFT, padx=10)

        self.btn_start = tk.Button(self.top_frame, text="Başlat", command=self.start_process, bg="green", fg="white")
        self.btn_start.pack(side=tk.RIGHT, padx=10)

        # Önizleme Alanı
        self.preview_label = tk.Label(root, text="Ekran görüntüsü burada belirecek...", bg="gray80")
        self.preview_label.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    def select_file(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if self.file_path:
            self.lbl_status.config(text=f"Seçildi: {os.path.basename(self.file_path)}")

    def update_preview(self, img_path):
        """Alınan ekran görüntüsünü formda gösterir"""
        img = Image.open(img_path)
        # Form boyutuna göre resmi ölçeklendir (önizleme amaçlı)
        img.thumbnail((850, 550)) 
        img_tk = ImageTk.PhotoImage(img)
        self.preview_label.config(image=img_tk, text="")
        self.preview_label.image = img_tk

    def process_links(self):
        if not self.file_path:
            messagebox.showerror("Hata", "Lütfen önce bir .txt dosyası seçin!")
            return

        with open(self.file_path, 'r', encoding='utf-8') as f:
            links = [line.strip() for line in f if line.strip()]

        if not links:
            messagebox.showwarning("Uyarı", "Dosya boş!")
            return

        # Selenium Ayarları
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

        if not os.path.exists("ekran_goruntuleri"):
            os.makedirs("ekran_goruntuleri")

        for index, url in enumerate(links):
            try:
                self.lbl_status.config(text=f"İşleniyor ({index+1}/{len(links)}): {url[:30]}...")
                driver.get(url)
                time.sleep(8) # Yüklenme beklemesi

                # Sayfa boyunu ayarla
                height = driver.execute_script("return document.body.parentNode.scrollHeight")
                driver.set_window_size(1920, height)
                
                save_path = f"ekran_goruntuleri/ad_{index+1}.png"
                driver.save_screenshot(save_path)
                
                # GUI'yi güncelle (Resmi göster)
                self.root.after(0, self.update_preview, save_path)

            except Exception as e:
                print(f"Hata: {e}")

        driver.quit()
        self.lbl_status.config(text="Tüm işlemler tamamlandı!", fg="green")
        self.is_running = False

    def start_process(self):
        if self.is_running:
            return
        self.is_running = True
        # Arayüzün donmaması için işlemi ayrı bir thread'de başlatıyoruz
        thread = threading.Thread(target=self.process_links)
        thread.daemon = True
        thread.start()

if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenshotApp(root)
    root.mainloop()
