from baglanti_kur import baglanti_kur
from tkinter import messagebox

def listele(tree):
    for i in tree.get_children():
        tree.delete(i)
    try:
        con = baglanti_kur()
        cur = con.cursor()
        cur.execute("SELECT id, abone_adi, adres FROM sayaclar ORDER BY id")
        for index, row in enumerate(cur.fetchall(), start=1):
            tree.insert("", "end", iid=str(row[0]), values=(index, row[1], row[2]))
    except Exception as e:
        messagebox.showerror("Hata", str(e))
    finally:
        con.close()
