from tkinter import messagebox
from baglanti_kur import baglanti_kur


  # ya da uygun bağlantı fonksiyonunu

def sayac_ekle(entry_abone, entry_adres, listele):
    abone = entry_abone.get()
    adres = entry_adres.get()
    if not abone or not adres:
        messagebox.showwarning("Uyarı", "Abone adı ve adres boş olamaz!")
        return

    try:
        con = baglanti_kur()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO sayaclar (abone_adi, adres) VALUES (%s, %s)",
            (abone, adres)
        )
        con.commit()
        messagebox.showinfo("Başarılı", "Sayaç eklendi!")
        listele()
        entry_abone.delete(0, "end")
        entry_adres.delete(0, "end")
    except Exception as e:
        messagebox.showerror("Hata", str(e))
    finally:
        con.close()
