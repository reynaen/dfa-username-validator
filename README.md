# Validator Username — DFA (Flask)

Aplikasi web untuk memvalidasi username Sistem Informasi Akademik menggunakan
konsep **Deterministic Finite Automaton (DFA)**.

## Studi Kasus
Implementasi DFA untuk validasi format username pada Sistem Informasi Akademik
berbasis web, dengan aturan bahasa:
- Diawali huruf (a–z / A–Z)
- Boleh mengandung angka (0–9)
- Boleh mengandung underscore (_)
- Panjang minimal 6 karakter

## Jenis Otomata yang Diimplementasikan
**Deterministic Finite Automaton (DFA)** dengan 8 state: `q0, q1, q2, q3, q4, q5, q6 (accepting), trap (dead state)`.

- State awal: `q0`
- State akhir (accepting): `q6`
- Karakter pertama yang bukan huruf, atau karakter apa pun selain huruf/angka/underscore, membawa mesin ke state `trap` (tidak bisa keluar lagi)

![Diagram Transisi DFA](dfa-diagram.png)

## Instalasi & Menjalankan Lokal
```bash
git clone https://github.com/reynaen/dfa-username-validator
cd dfa-username-validator
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 app.py
```
Buka `http://127.0.0.1:5000` di browser.

## Struktur Proyek
```
├── app.py                 # logika DFA + endpoint Flask
├── Procfile
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Tautan
- Aplikasi live: https://www.dfa-username-validator-reyna.my.id/
