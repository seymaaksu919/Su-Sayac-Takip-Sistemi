import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from baglanti_kur import baglanti_kur
from sayac_rapor import pdf_rapor_olustur


class SuSayacGUI:
    def __init__(self, root, sayac_ekle_func, sayac_guncelle_func, sayac_sil_func, listele_func, okuma_ekle_func, okumalar_listele_func):
        self.root = root
        self.root.title("TEKSAN Ölçüm Sistemleri")
        self.root.geometry("980x680")
        self.root.resizable(False, False)
        self.root.configure(bg="#220000")

        self.sayac_ekle = sayac_ekle_func
        self.sayac_guncelle = sayac_guncelle_func
        self.sayac_sil = sayac_sil_func
        self.listele = listele_func
        self.okuma_ekle = okuma_ekle_func
        self.okumalar_listele = okumalar_listele_func

        self._configure_style()
        self._build_header()
        self._build_notebook()
        self._build_sayac_tab()
        self._build_rapor_tab()
        self._build_grafik_tab()

        self.listele(self.tree)

    def _configure_style(self):
        style = ttk.Style(self.root)
        try:
            style.theme_use('clam')
        except Exception:
            pass
        style.configure('TNotebook', background='#220000', borderwidth=0)
        style.configure('TNotebook.Tab', background='#440000', foreground='white', padding=(12, 10), font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', '#880000')])
        style.configure('Treeview', background='#2d0000', fieldbackground='#2d0000', foreground='white', rowheight=24, bordercolor='#660000', borderwidth=1)
        style.configure('Treeview.Heading', background='#770000', foreground='white', relief='flat')
        style.configure('TLabelframe', background='#220000', foreground='white')
        style.configure('TLabelframe.Label', background='#220000', foreground='white', font=('Segoe UI', 10, 'bold'))
        style.configure('TButton', background='#770000', foreground='white', padding=6)
        style.configure('TLabel', background='#220000', foreground='white')

    def _build_header(self):
        header = tk.Frame(self.root, bg='#390000', height=70)
        header.place(x=0, y=0, width=980, height=70)

        title = tk.Label(header, text='TEKSAN ÖLÇÜM SİSTEMLERİ', bg='#390000', fg='white', font=('Segoe UI', 18, 'bold'))
        title.place(x=20, y=12)

        subtitle = tk.Label(header, text='Sayaç izleme, okuma ve grafik raporlama', bg='#390000', fg='#dddddd', font=('Segoe UI', 10))
        subtitle.place(x=22, y=42)

    def _build_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.place(x=10, y=80, width=960, height=590)

        self.tab_sayac = ttk.Frame(self.notebook)
        self.tab_rapor = ttk.Frame(self.notebook)
        self.tab_grafik = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_sayac, text='Sayaç Yönetimi')
        self.notebook.add(self.tab_rapor, text='PDF Raporlama')
        self.notebook.add(self.tab_grafik, text='Grafikler')

    def _build_sayac_tab(self):
        self.frame_form = ttk.LabelFrame(self.tab_sayac, text='Sayaç Bilgileri')
        self.frame_form.place(x=10, y=10, width=450, height=170)

        tk.Label(self.frame_form, text='Abone Adı').grid(row=0, column=0, padx=8, pady=8, sticky='w')
        self.entry_abone = tk.Entry(self.frame_form, bg='#3e0000', fg='white', insertbackground='white', relief='flat')
        self.entry_abone.grid(row=0, column=1, padx=8, pady=8, sticky='ew')

        tk.Label(self.frame_form, text='Adres').grid(row=1, column=0, padx=8, pady=8, sticky='w')
        self.entry_adres = tk.Entry(self.frame_form, bg='#3e0000', fg='white', insertbackground='white', relief='flat')
        self.entry_adres.grid(row=1, column=1, padx=8, pady=8, sticky='ew')

        self.frame_form.columnconfigure(1, weight=1)

        self.btn_style = {'bg': '#880000', 'fg': 'white', 'activebackground': '#aa0000', 'activeforeground': 'white', 'bd': 0, 'width': 12}
        self.btn_frame = tk.Frame(self.frame_form, bg='#220000')
        self.btn_frame.grid(row=2, column=0, columnspan=2, pady=10)

        tk.Button(self.btn_frame, text='Ekle', command=self.btn_ekle_click, **self.btn_style).grid(row=0, column=0, padx=5)
        tk.Button(self.btn_frame, text='Güncelle', command=self.btn_guncelle_click, **self.btn_style).grid(row=0, column=1, padx=5)
        tk.Button(self.btn_frame, text='Sil', command=self.btn_sil_click, **self.btn_style).grid(row=0, column=2, padx=5)

        self.tree = ttk.Treeview(self.tab_sayac, columns=('row_no', 'abone_adi', 'adres'), show='headings', selectmode='browse')
        self.tree.heading('row_no', text='ID')
        self.tree.heading('abone_adi', text='Abone Adı')
        self.tree.heading('adres', text='Adres')
        self.tree.column('row_no', width=50, anchor='center')
        self.tree.column('abone_adi', width=180)
        self.tree.column('adres', width=200)
        self.tree.place(x=10, y=190, width=450, height=380)

        scroll_sayac = ttk.Scrollbar(self.tab_sayac, orient='vertical', command=self.tree.yview)
        scroll_sayac.place(x=460, y=190, height=380)
        self.tree.configure(yscrollcommand=scroll_sayac.set)

        self.label_secilen = tk.Label(self.tab_sayac, text='Seçili Sayaç: Yok', bg='#220000', fg='white', font=('Segoe UI', 10, 'bold'))
        self.label_secilen.place(x=480, y=15)

        self.tree_okumalar = ttk.Treeview(self.tab_sayac, columns=('sayac_id', 'okuma_tarihi', 'okuma_degeri'), show='headings', selectmode='browse')
        self.tree_okumalar.heading('sayac_id', text='Sayaç ID')
        self.tree_okumalar.heading('okuma_tarihi', text='Okuma Tarihi')
        self.tree_okumalar.heading('okuma_degeri', text='Okuma Değeri')
        self.tree_okumalar.column('sayac_id', width=50, anchor='center')
        self.tree_okumalar.column('okuma_tarihi', width=130)
        self.tree_okumalar.column('okuma_degeri', width=120)
        self.tree_okumalar.place(x=480, y=190, width=470, height=220)

        scroll_okuma = ttk.Scrollbar(self.tab_sayac, orient='vertical', command=self.tree_okumalar.yview)
        scroll_okuma.place(x=950, y=190, height=220)
        self.tree_okumalar.configure(yscrollcommand=scroll_okuma.set)

        self.frame_okuma_ekle = ttk.LabelFrame(self.tab_sayac, text='Okuma Ekle')
        self.frame_okuma_ekle.place(x=480, y=420, width=470, height=150)

        tk.Label(self.frame_okuma_ekle, text='Okuma Tarihi (YYYY-MM-DD)').grid(row=0, column=0, padx=8, pady=8, sticky='w')
        self.entry_okuma_tarih = tk.Entry(self.frame_okuma_ekle, bg='#3e0000', fg='white', insertbackground='white', relief='flat')
        self.entry_okuma_tarih.grid(row=0, column=1, padx=8, pady=8, sticky='ew')

        tk.Label(self.frame_okuma_ekle, text='Okuma Değeri').grid(row=1, column=0, padx=8, pady=8, sticky='w')
        self.entry_okuma_degeri = tk.Entry(self.frame_okuma_ekle, bg='#3e0000', fg='white', insertbackground='white', relief='flat')
        self.entry_okuma_degeri.grid(row=1, column=1, padx=8, pady=8, sticky='ew')

        self.frame_okuma_ekle.columnconfigure(1, weight=1)
        tk.Button(self.frame_okuma_ekle, text='Okuma Ekle', command=self.btn_okuma_ekle_click, **self.btn_style).grid(row=0, column=2, rowspan=2, padx=10)

        self.tree.bind('<<TreeviewSelect>>', self.secileni_yukle)

    def _build_rapor_tab(self):
        frame = ttk.LabelFrame(self.tab_rapor, text='PDF Raporlama')
        frame.place(x=10, y=10, width=940, height=520)

        tk.Label(frame, text='Seçili sayaç için PDF raporu oluşturmak üzere bir sayaç seçin.', bg='#220000', fg='white', font=('Segoe UI', 10)).place(x=12, y=12)
        tk.Button(frame, text='PDF Rapor Oluştur', command=lambda: pdf_rapor_olustur(self), **self.btn_style).place(x=12, y=50)

        self.rapor_status = tk.Label(frame, text='Rapor durumu: Beklemede', bg='#220000', fg='white', font=('Segoe UI', 10))
        self.rapor_status.place(x=12, y=90)

    def _build_grafik_tab(self):
        self.grafik_frame = ttk.LabelFrame(self.tab_grafik, text='Sayaç Değer Grafiği')
        self.grafik_frame.place(x=10, y=10, width=940, height=520)

        self.figure = Figure(figsize=(9.1, 4.8), dpi=100, facecolor='#220000')
        self.ax = self.figure.add_subplot(111)
        self.ax.set_facecolor('#2d0000')
        self.ax.tick_params(colors='white', labelcolor='white')
        self.ax.spines['bottom'].set_color('white')
        self.ax.spines['top'].set_color('white')
        self.ax.spines['left'].set_color('white')
        self.ax.spines['right'].set_color('white')
        self.ax.title.set_color('white')
        self.ax.xaxis.label.set_color('white')
        self.ax.yaxis.label.set_color('white')

        self.canvas = FigureCanvasTkAgg(self.figure, master=self.grafik_frame)
        self.canvas.get_tk_widget().place(x=10, y=10, width=920, height=500)

        self.graph_info = tk.Label(self.tab_grafik, text='Grafik için bir sayaç seçin ve sayaç verilerini listeleyin.', bg='#220000', fg='white', font=('Segoe UI', 10))
        self.graph_info.place(x=10, y=540)

        tk.Button(self.tab_grafik, text='Grafiği Yenile', command=self.grafik_guncelle, bg='#880000', fg='white', activebackground='#aa0000', activeforeground='white', bd=0, width=16).place(x=770, y=538)

    def btn_ekle_click(self):
        self.sayac_ekle(self.entry_abone, self.entry_adres, lambda: self.listele(self.tree))

    def btn_guncelle_click(self):
        self.sayac_guncelle(self.tree, self.entry_abone, self.entry_adres, lambda: self.listele(self.tree))

    def btn_sil_click(self):
        self.sayac_sil(self.tree, self.entry_abone, self.entry_adres, lambda: self.listele(self.tree))

    def btn_okuma_ekle_click(self):
        self.okuma_ekle(self)
        self.grafik_guncelle()

    def secileni_yukle(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        sayac_id = int(selected)
        values = self.tree.item(selected)['values']
        self.entry_abone.delete(0, tk.END)
        self.entry_abone.insert(0, values[1])
        self.entry_adres.delete(0, tk.END)
        self.entry_adres.insert(0, values[2])
        self.label_secilen.config(text=f'Seçili Sayaç: {sayac_id} - {values[1]}')
        self.okumalar_listele(self)
        self.grafik_guncelle()

    def grafik_guncelle(self):
        selected = self.tree.focus()
        if not selected:
            self._show_empty_graph('Lütfen önce bir sayaç seçin.')
            return

        sayac_id = int(selected)
        try:
            con = baglanti_kur()
            cur = con.cursor()
            cur.execute('SELECT okuma_tarihi, okuma_degeri FROM okumalar WHERE sayac_id=%s ORDER BY okuma_tarihi', (sayac_id,))
            rows = cur.fetchall()
            con.close()
        except Exception as e:
            self._show_empty_graph(f'Hata: {e}')
            return

        if not rows:
            self._show_empty_graph('Bu sayaç için henüz okuma kaydı yok.')
            return

        dates = [row[0] for row in rows]
        values = [float(row[1]) for row in rows]

        self.ax.clear()
        self.ax.set_facecolor('#2d0000')
        self.ax.plot(dates, values, marker='o', color='#ff6b6b', linewidth=2)
        self.ax.fill_between(dates, values, color='#ff6b6b', alpha=0.2)
        self.ax.set_title('Sayaç Okuma Değerleri', color='white', fontsize=12)
        self.ax.set_xlabel('Tarih', color='white')
        self.ax.set_ylabel('Okuma Değeri', color='white')
        self.ax.tick_params(colors='white', labelcolor='white')
        self.ax.spines['bottom'].set_color('white')
        self.ax.spines['top'].set_color('white')
        self.ax.spines['left'].set_color('white')
        self.ax.spines['right'].set_color('white')
        self.ax.grid(color='#550000', linestyle='--', alpha=0.7)

        self.canvas.draw()
        self.graph_info.config(text=f'Grafik: {self.tree.item(selected)["values"][1]} - Son {len(values)} okuma')

    def _show_empty_graph(self, message):
        self.ax.clear()
        self.ax.set_facecolor('#2d0000')
        self.ax.text(0.5, 0.5, message, color='white', ha='center', va='center', fontsize=12)
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.canvas.draw()
        self.graph_info.config(text=message)
