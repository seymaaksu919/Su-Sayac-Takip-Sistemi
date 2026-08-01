from tkinter import messagebox
from baglanti_kur import baglanti_kur




def okumalar_listele(gui):
    """
    Seçili sayaç ID'sine göre okumaları TreeView'da listele.
    `gui` parametresi, GUI nesnesi veya ilgili widget'ları içeren bir objedir.
    """
    tree_okumalar = gui.tree_okumalar
    selected = gui.tree.focus()
    if not selected:
        return
    sayac_id = int(selected)

    # Önceki listeyi temizle
    for i in tree_okumalar.get_children():
        tree_okumalar.delete(i)

    con = baglanti_kur()
    cur = con.cursor()
    cur.execute(
        "SELECT sayac_id, okuma_tarihi, okuma_degeri FROM okumalar WHERE sayac_id=%s ORDER BY okuma_tarihi DESC",
        (sayac_id,)
    )
    rows = cur.fetchall()
    for row in rows:
        tree_okumalar.insert("", "end", values=row)
    con.close()


def okuma_ekle(gui):
    """
    Yeni okuma ekle.
    GUI'deki okuma tarih ve değer giriş alanlarını kullanır.
    """
    selected = gui.tree.focus()
    if not selected:
        messagebox.showwarning("Uyarı", "Lütfen önce bir sayaç seçin.")
        return
    sayac_id = int(selected)

    tarih = gui.entry_okuma_tarih.get()
    deger = gui.entry_okuma_degeri.get()

    if not tarih or not deger:
        messagebox.showwarning("Uyarı", "Okuma tarihi ve değeri boş olamaz!")
        return

    con = None
    try:
        con = baglanti_kur()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO okumalar (sayac_id, okuma_tarihi, okuma_degeri) VALUES (%s, %s, %s)",
            (sayac_id, tarih, deger)
        )
        con.commit()
        messagebox.showinfo("Başarılı", "Okuma eklendi.")
        okumalar_listele(gui)
        gui.entry_okuma_tarih.delete(0, "end")
        gui.entry_okuma_degeri.delete(0, "end")
    except Exception as e:
        messagebox.showerror("Hata", str(e))
    finally:
        if con is not None:
            con.close()
