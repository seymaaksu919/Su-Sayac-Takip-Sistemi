from baglanti_kur import baglanti_kur
from tkinter import messagebox

def sayac_sil(tree, entry_abone, entry_adres, listele):
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Uyarı", "Lütfen silinecek satırı seçin.")
        return
    sayac_id = int(selected)
    cevap = messagebox.askyesno("Onay", f"{sayac_id} ID'li sayacı silmek istiyor musunuz?")
    if not cevap:
        return
    try:
        con = baglanti_kur()
        cur = con.cursor()
        cur.execute("DELETE FROM sayaclar WHERE id=%s", (sayac_id,))
        con.commit()
        messagebox.showinfo("Başarılı", "Sayaç silindi.")
        listele()
        entry_abone.delete(0, "end")
        entry_adres.delete(0, "end")
    except Exception as e:
        messagebox.showerror("Hata", str(e))
    finally:
        con.close()
