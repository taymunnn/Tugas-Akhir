import tkinter as tk

soal = [
    (1, "Anime", "Tokoh utama One Piece yang bertopi jerami", "LUFFY", 0, 3, "menurun"),
    (2, "Bahasa Inggris", "Bahasa Inggris dari 'buku'", "BOOK", 0, 5, "menurun"),
    (3, "Anime", "Ninja berambut pirang dari desa Konoha", "NARUTO", 1, 0, "mendatar"),
    (4, "Pengetahuan Umum", "Benua terbesar di dunia", "ASIA", 1, 1, "menurun"),
    (5, "Bahasa Indonesia", "Lawan kata dari 'besar'", "KECIL", 3, 5, "mendatar"),
]

kunci = {}  
nomor = {}   
for no, kat, tanya, jwb, r, c, arah in soal:
    nomor[(r, c)] = no
    for k in range(len(jwb)):
        if arah == "menurun":
            kunci[(r + k, c)] = jwb[k]
        else:
            kunci[(r, c + k)] = jwb[k]

root = tk.Tk()
root.title("TTS Nyambung")
root.geometry("700x680")
root.configure(bg="#f5f5f5")

tk.Label(root, text="TEKA-TEKI SILANG", font=("Arial", 18, "bold"),
         bg="#f5f5f5").pack(pady=(10, 0))
label_skor = tk.Label(root, text="Skor: 0 / 100", font=("Arial", 12),
                      bg="#f5f5f5")
label_skor.pack()

papan = tk.Frame(root, bg="#f5f5f5")
papan.pack(pady=10)

entri = {}        
teks = {}        
terakhir = None  

def perbaiki(sv):
    """Batasi isi kotak: 1 huruf saja, otomatis huruf besar."""
    t = sv.get()
    baru = t[-1:].upper()
    if not baru.isalpha():
        baru = ""
    if t != baru:
        sv.set(baru)

def fokus(kotak):
    global terakhir
    terakhir = kotak

for (r, c), huruf in kunci.items():
    bingkai = tk.Frame(papan, width=46, height=46)
    bingkai.grid(row=r, column=c, padx=1, pady=1)
    bingkai.pack_propagate(False)

    sv = tk.StringVar()
    sv.trace_add("write", lambda *a, s=sv: perbaiki(s))
    e = tk.Entry(bingkai, textvariable=sv, justify="center",
                 font=("Arial", 16, "bold"), bd=1, relief="solid", bg="white")
    e.pack(fill="both", expand=True)
    e.bind("<FocusIn>", lambda ev, k=(r, c): fokus(k))

    if (r, c) in nomor:  
        tk.Label(bingkai, text=str(nomor[(r, c)]), font=("Arial", 7),
                 bg="white").place(x=1, y=0)

    entri[(r, c)] = e
    teks[(r, c)] = sv

petunjuk = tk.Frame(root, bg="#f5f5f5")
petunjuk.pack(fill="x", padx=20)

for judul, arah_soal in (("MENURUN", "menurun"), ("MENDATAR", "mendatar")):
    isi = judul + "\n"
    for no, kat, tanya, jwb, r, c, arah in soal:
        if arah == arah_soal:
            isi += str(no) + ". [" + kat + "] " + tanya + " (" + str(len(jwb)) + " huruf)\n"
    tk.Label(petunjuk, text=isi, font=("Arial", 10), bg="#f5f5f5",
             justify="left", anchor="w").pack(fill="x", pady=2)

skor = 0

def cek():
    """Cek semua kotak: hijau = benar, merah = salah, putih = kosong."""
    global skor
    for kotak, huruf in kunci.items():
        isi = teks[kotak].get()
        if isi == "":
            entri[kotak].config(bg="white")
        elif isi == huruf:
            entri[kotak].config(bg="#a5d6a7")
        else:
            entri[kotak].config(bg="#ef9a9a")

    skor = 0
    for no, kat, tanya, jwb, r, c, arah in soal:
        benar = True
        for k in range(len(jwb)):
            if arah == "menurun":
                kotak = (r + k, c)
            else:
                kotak = (r, c + k)
            if teks[kotak].get() != jwb[k]:
                benar = False
        if benar:
            skor += 20

    label_skor.config(text="Skor: " + str(skor) + " / 100")
    if skor == 100:
        label_status.config(text="SELESAI! Semua jawaban benar!",
                            fg="blue", font=("Arial", 12, "bold"))
    else:
        label_status.config(text="Kata yang benar: " + str(skor // 20) + " dari 5",
                            fg="black", font=("Arial", 10))

def hint():
    """Buka huruf pada kotak yang terakhir diklik."""
    if terakhir is None:
        label_status.config(text="Klik dulu kotak yang mau dibantu.", fg="red",
                            font=("Arial", 10))
        return
    teks[terakhir].set(kunci[terakhir])
    entri[terakhir].config(bg="#ffe082")

def reset():
    global skor
    skor = 0
    for kotak in kunci:
        teks[kotak].set("")
        entri[kotak].config(bg="white")
    label_skor.config(text="Skor: 0 / 100")
    label_status.config(text="Papan sudah dikosongkan.", fg="black",
                        font=("Arial", 10))

baris_tombol = tk.Frame(root, bg="#f5f5f5")
baris_tombol.pack(pady=8)
tk.Button(baris_tombol, text="Cek Jawaban", width=14, command=cek).pack(side="left", padx=4)
tk.Button(baris_tombol, text="Hint", width=10, command=hint).pack(side="left", padx=4)
tk.Button(baris_tombol, text="Reset", width=10, command=reset).pack(side="left", padx=4)

label_status = tk.Label(root, text="Isi huruf di kotak, lalu tekan Cek Jawaban.",
                        font=("Arial", 10), bg="#f5f5f5")
label_status.pack(pady=4)

root.mainloop()
