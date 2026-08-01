from baglanti_kur import baglanti_kur
from tkinter import messagebox



def sayac_guncelle(tree, entry_abone, entry_adres, listele):
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Uyarı", "Lütfen güncellenecek satırı seçin.")
        return
    sayac_id = int(selected)
    try:
        con = baglanti_kur()
        cur = con.cursor()
        cur.execute(
            "UPDATE sayaclar SET abone_adi=%s, adres=%s WHERE id=%s",
            (entry_abone.get(), entry_adres.get(), sayac_id)
        )
        con.commit()
        messagebox.showinfo("Başarılı", "Sayaç güncellendi.")
        listele()
    except Exception as e:
        messagebox.showerror("Hata", str(e))
    finally:
        con.close()
