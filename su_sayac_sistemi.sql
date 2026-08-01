CREATE DATABASE su_sayac_sistemi;

USE su_sayac_sistemi;

CREATE TABLE sayaclar (
    id INT AUTO_INCREMENT PRIMARY KEY,
    abone_adi VARCHAR(100) NOT NULL,
    adres VARCHAR(255) NOT NULL
);


CREATE TABLE okumalar (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sayac_id INT NOT NULL,
    okuma_tarihi DATE NOT NULL,
    okuma_degeri DECIMAL(10,2) NOT NULL,
    
    CONSTRAINT fk_okuma_sayac
        FOREIGN KEY (sayac_id)
        REFERENCES sayaclar(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


SHOW TABLES;
DESCRIBE sayaclar;

INSERT INTO sayaclar (abone_adi, adres)
VALUES
('Ahmet Yılmaz', 'İstanbul, Kadıköy'),
('Ayşe Demir', 'İstanbul, Üsküdar');



INSERT INTO okumalar (sayac_id, okuma_tarihi, okuma_degeri)
VALUES
(1, '2025-07-01', 125.50),
(1, '2025-07-15', 138.75),
(2, '2025-07-01', 210.00);


USE su_sayac_sistemi;

-- Önce sayaç kayıtlarını ekleyelim
INSERT INTO sayaclar (abone_adi, adres) VALUES
('Ahmet Yılmaz', 'Kadıköy, İstanbul'),
('Ayşe Demir', 'Üsküdar, İstanbul'),
('Mehmet Kaya', 'Beşiktaş, İstanbul'),
('Zeynep Şahin', 'Ataşehir, İstanbul'),
('Murat Çelik', 'Bakırköy, İstanbul'),
('Elif Aydın', 'Maltepe, İstanbul'),
('Can Öztürk', 'Kartal, İstanbul'),
('Buse Arslan', 'Pendik, İstanbul'),
('Emre Kılıç', 'Beylikdüzü, İstanbul'),
('Seda Koç', 'Avcılar, İstanbul');



INSERT INTO okumalar (sayac_id, okuma_tarihi, okuma_degeri) VALUES

-- Ahmet Yılmaz
(1, '2026-06-01', 120.50),
(1, '2026-06-15', 128.75),
(1, '2026-07-01', 137.20),
(1, '2026-07-15', 145.80),

-- Ayşe Demir
(2, '2026-06-01', 210.00),
(2, '2026-06-15', 219.40),
(2, '2026-07-01', 228.90),
(2, '2026-07-15', 237.50),

-- Mehmet Kaya
(3, '2026-06-01', 85.30),
(3, '2026-06-15', 91.20),
(3, '2026-07-01', 98.60),
(3, '2026-07-15', 105.10),

-- Zeynep Şahin
(4, '2026-06-01', 340.00),
(4, '2026-06-15', 351.50),
(4, '2026-07-01', 364.20),
(4, '2026-07-15', 376.80),

-- Murat Çelik
(5, '2026-06-01', 156.70),
(5, '2026-06-15', 163.40),
(5, '2026-07-01', 171.90),
(5, '2026-07-15', 179.30),

-- Elif Aydın
(6, '2026-06-01', 92.00),
(6, '2026-06-15', 97.80),
(6, '2026-07-01', 104.50),
(6, '2026-07-15', 112.10),

-- Can Öztürk
(7, '2026-06-01', 250.00),
(7, '2026-06-15', 259.30),
(7, '2026-07-01', 269.80),
(7, '2026-07-15', 278.60),

-- Buse Arslan
(8, '2026-06-01', 67.50),
(8, '2026-06-15', 72.20),
(8, '2026-07-01', 78.90),
(8, '2026-07-15', 84.30),

-- Emre Kılıç
(9, '2026-06-01', 415.00),
(9, '2026-06-15', 427.60),
(9, '2026-07-01', 441.20),
(9, '2026-07-15', 455.90),

-- Seda Koç
(10, '2026-06-01', 132.40),
(10, '2026-06-15', 139.10),
(10, '2026-07-01', 146.80),
(10, '2026-07-15', 154.50);


SELECT * FROM sayaclar;
SELECT * FROM okumalar;
