import tkinter as tk
from gui import SuSayacGUI

from sayac_ekle import sayac_ekle
from sayac_guncelle import sayac_guncelle
from sayac_sil import sayac_sil
from sayac_listele import listele
from sayac_okuma import okuma_ekle, okumalar_listele

root = tk.Tk()

app = SuSayacGUI(
    root,
    sayac_ekle_func=sayac_ekle,
    sayac_guncelle_func=sayac_guncelle,
    sayac_sil_func=sayac_sil,
    listele_func=listele,
    okuma_ekle_func=okuma_ekle,
    okumalar_listele_func=okumalar_listele
)

root.mainloop()
