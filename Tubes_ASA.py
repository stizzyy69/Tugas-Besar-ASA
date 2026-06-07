# Nama: Wipin Saputra Poh
# NIM: 24060124130080
# Kelas: C

# Data paket wisata
# Harga dalam ribuan Rupiah (800 = 800K = 800.000)
nama_paket = [
    "City Tour Bandung", 
    "Eksplorasi Bali 3H2M", 
    "Sailing Komodo 3H2M", 
    "Staycation Puncak", 
    "Trip Bromo Midnight", 
    "Snorkeling Nusa Penida", 
    "Raja Ampat Exclusive"
]
harga = [1000, 2500, 2500, 800, 1200, 1500, 4500]
rating = [15, 35, 35, 10, 14, 18, 65]

budget = 5000 
n_paket = len(nama_paket)

# Algoritma Greedy
def greedy():
    print("\n===HASIL GREEDY===")

    # Bikin array gabungan agar gampang di sort berdasarkan rasio
    data_gabungan = []
    for i in range (n_paket):
        rasio = rating[i] / harga[i]
        data_gabungan.append([nama_paket[i], harga[i], rating[i], rasio])

    # Sorting dari rasio paling besar ke yang paling kecil
    def ambil_ratio(data):
        return data[3]
    
    data_gabungan.sort(key=ambil_ratio, reverse=True)

    total_harga = 0
    total_rating = 0

    for data in data_gabungan:
        # Kalau harga masih masuk budget, ambil paketnya
        if total_harga + data[1] <= budget:
            total_harga += data[1]
            total_rating += data[2]
            print(f"- {data[0]}")

    print(f"Total Harga     : {total_harga}")
    print(f"Total Rating    : {total_rating}")

# Algoritma Backtracking
rating_terbaik = 0
harga_terbaik = 0
pilihan_terbaik = []

def rekursif_backtrack(index, total_harga, total_rating, pilihan_sementara):
    global rating_terbaik, harga_terbaik, pilihan_terbaik

    # Base case: kalau budget jebol, langsung stop cabang ini
    if total_harga > budget:
        return
    
    # Update nilai rating terbaik kalau nemu nilai yang lebih besar
    if total_rating > rating_terbaik:
        rating_terbaik = total_rating
        harga_terbaik = total_harga
        pilihan_terbaik = pilihan_sementara[:]

    # Kalau udah ngecek sampai paket terakhir, stop
    if index == n_paket:
        return
    
    # Opsi 1: ambil paket
    pilihan_sementara.append(nama_paket[index])
    rekursif_backtrack(index + 1, total_harga + harga[index], total_rating + rating[index], pilihan_sementara)

    # Opsi 2: gk jadi ngambil paket
    pilihan_sementara.pop()
    rekursif_backtrack(index + 1, total_harga, total_rating, pilihan_sementara)

def backtracking():
    global rating_terbaik, harga_terbaik, pilihan_terbaik

    rating_terbaik = 0
    harga_terbaik = 0
    pilihan_terbaik = []

    rekursif_backtrack(0,0,0,[])
    print("\n===HASIL BACKTRACK===")
    for p in pilihan_terbaik:
        print(f"- {p}")
    print(f"Total Harga     : {harga_terbaik}")
    print(f"Total Rating    : {rating_terbaik}")

# Algoritma Hill Climbing
def hitung_nilai_hc(state):
    h = 0
    r = 0
    for i in range(n_paket):
        if state[i] == 1:
            h += harga[i]
            r += rating[i]
    return h, r

def hill_climbing():
    print("\n===HASIL HILL CLIMBING===")

    # Start awal: di set 0 semua (belum pilih apa apa)
    state_sekarang = [0] * n_paket
    harga_sekarang, rating_sekarang = hitung_nilai_hc(state_sekarang)

    while True:
        rating_tetangga_terbaik = rating_sekarang
        harga_tetangga_terbaik = harga_sekarang
        state_tetangga_terbaik = state_sekarang[:]

        ada_yang_lebih_baik = False

        # Cek tetangga di sekitarnya dengan cara ubah 1 pilihan (flip 0 ke 1 atau 1 ke 0)
        for i in range(n_paket):
            state_baru = state_sekarang[:]
            state_baru[i] = 1 if state_baru[i] == 0 else 0

            h_baru, r_baru = hitung_nilai_hc(state_baru)

            # Syarat pindah: budget harus cukup & ratingnya harus lebih besar
            if h_baru <= budget and r_baru > rating_tetangga_terbaik:
                rating_tetangga_terbaik = r_baru
                harga_tetangga_terbaik = h_baru
                state_tetangga_terbaik = state_baru[:]
                ada_yang_lebih_baik = True

        # Kalau nemu tetangga yg lebih bagus, kita naik ke state tetangga tersebut
        if ada_yang_lebih_baik:
            state_sekarang = state_tetangga_terbaik
            rating_sekarang = rating_tetangga_terbaik
            harga_sekarang = harga_tetangga_terbaik
        else:
            # Kalau mentok (gk ada tetangga yg lebih bagus, berarti udah di puncak)
            break

    # Print hasil akhirnya
    for i in range(n_paket):
        if state_sekarang[i] == 1:
            print(f"- {nama_paket[i]}")
    print(f"Total Harga     : {harga_sekarang}")
    print(f"Total Rating    : {rating_sekarang}")

# Jalankan program
greedy()
backtracking()
hill_climbing()
