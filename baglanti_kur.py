import mysql.connector

def baglanti_kur():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Password",
        database="su_sayac_sistemi"
    )

baglanti = baglanti_kur()

if baglanti.is_connected():
    print("MySQL bağlantısı başarılı!")

baglanti.close()
