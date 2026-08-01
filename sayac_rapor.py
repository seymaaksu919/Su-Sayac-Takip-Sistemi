import os
from datetime import datetime
from tkinter import messagebox
from baglanti_kur import baglanti_kur


def pdf_rapor_olustur(gui):
    selected = gui.tree.focus()
    if not selected:
        messagebox.showwarning("Uyarı", "Lütfen önce bir sayaç seçin.")
        return

    sayac_id = int(selected)
    try:
        con = baglanti_kur()
        cur = con.cursor()
        cur.execute("SELECT abone_adi, adres FROM sayaclar WHERE id=%s", (sayac_id,))
        sayac = cur.fetchone()
        if not sayac:
            messagebox.showerror("Hata", "Seçilen sayaç bulunamadı.")
            return

        abone_adi, adres = sayac
        cur.execute(
            "SELECT okuma_tarihi, okuma_degeri FROM okumalar WHERE sayac_id=%s ORDER BY okuma_tarihi",
            (sayac_id,)
        )
        okumalar = cur.fetchall()
    except Exception as e:
        messagebox.showerror("Hata", str(e))
        return
    finally:
        con.close()

    if not okumalar:
        messagebox.showwarning("Uyarı", "Bu sayaç için okuma kaydı yok.")
        return

    try:
        from fpdf import FPDF
    except ImportError:
        messagebox.showerror(
            "Hata",
            "PDF kütüphanesi bulunamadı. `pip install fpdf2` ile yükleyin."
        )
        return

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        messagebox.showerror(
            "Hata",
            "Grafik kütüphanesi bulunamadı. `pip install matplotlib` ile yükleyin."
        )
        return

    try:
        pdf = FPDF(format='A4')
        pdf.add_page()

        font_path = None
        for path in [r'C:\Windows\Fonts\arial.ttf', r'C:\Windows\Fonts\calibri.ttf']:
            if os.path.exists(path):
                font_path = path
                break

        if not font_path:
            messagebox.showerror(
                "Hata",
                "Unicode destekli font bulunamadı. Lütfen Windows font klasöründe arial.ttf veya calibri.ttf olduğundan emin olun."
            )
            return

        pdf.add_font('UnicodeFont', '', font_path, uni=True)
        pdf.add_font('UnicodeFont', 'B', font_path, uni=True)

        pdf.set_font('UnicodeFont', 'B', 16)
        pdf.cell(0, 10, f'Sayaç Raporu - ID {sayac_id}', ln=True)

        pdf.set_font('UnicodeFont', '', 12)
        pdf.ln(4)
        pdf.cell(0, 8, f'Abone Adı: {abone_adi}', ln=True)
        pdf.cell(0, 8, f'Adres: {adres}', ln=True)
        pdf.cell(0, 8, f'Rapor Tarihi: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', ln=True)
        pdf.ln(8)

        # Grafik oluştur
        tarih_listesi = [str(okuma_tarihi) for okuma_tarihi, _ in okumalar]
        deger_listesi = [float(okuma_degeri) for _, okuma_degeri in okumalar]

        plt.figure(figsize=(8, 3.5), dpi=200)
        plt.plot(tarih_listesi, deger_listesi, marker='o', color='#007acc')
        plt.title('Sayaç Okuma Grafiği')
        plt.xlabel('Tarih')
        plt.ylabel('Okuma Değeri')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()

        grafik_dosya = os.path.abspath(f'sayac_rapor_{sayac_id}_grafik.png')
        plt.savefig(grafik_dosya)
        plt.close()

        pdf.image(grafik_dosya, x=15, y=pdf.get_y(), w=180)
        pdf.ln(100)

        pdf.set_font('UnicodeFont', 'B', 12)
        pdf.cell(70, 8, 'Okuma Tarihi', border=1)
        pdf.cell(70, 8, 'Okuma Değeri', border=1, ln=True)
        pdf.set_font('UnicodeFont', '', 12)

        for okuma_tarihi, okuma_degeri in okumalar:
            pdf.cell(70, 8, str(okuma_tarihi), border=1)
            pdf.cell(70, 8, str(okuma_degeri), border=1, ln=True)

        filename = os.path.abspath(f'sayac_rapor_{sayac_id}.pdf')
        pdf.output(filename)

        if os.path.exists(grafik_dosya):
            os.remove(grafik_dosya)

        messagebox.showinfo("Başarılı", f"PDF raporu oluşturuldu:\n{filename}")
    except Exception as e:
        messagebox.showerror("Hata", str(e))
