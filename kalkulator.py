from colorama import Fore, Style, init
init(autoreset=True)

def penjumlahan(*args):
    """Menjumlahkan semua angka"""
    return sum(args)
2
def pengurangan(*args):
    """Mengurangkan angka secara berurutan"""
    hasil = args[0]
    for num in args[1:]:
        hasil -= num
    return hasil

def perkalian(*args):
    """Mengalikan semua angka"""
    hasil = 1
    for num in args:
        hasil *= num
    return hasil

def pembagian(*args):
    """Membagi angka secara berurutan"""
    hasil = args[0]
    for num in args[1:]:
        if num == 0:
            return "Error: Tidak bisa dibagi nol"
        hasil /= num
    return hasil

def modulus(*args):
    """Modulus angka secara berurutan"""
    hasil = args[0]
    for num in args[1:]:
        if num == 0:
            return "Error: Modulus tidak bisa dibagi nol"
        hasil %= num
    return hasil

def pangkat(a, b):
    """Hanya menerima 2 angka untuk operasi pangkat"""
    return a ** b


OPERASI = {
    "1": ("Penjumlahan", penjumlahan),
    "2": ("Pengurangan", pengurangan),
    "3": ("Perkalian", perkalian),
    "4": ("Pembagian", pembagian),
    "5": ("Modulus", modulus),
    "6": ("Pangkat (hanya 2 angka)", pangkat),
}

def garis():
    print(Fore.YELLOW + "="*40)

def tampil_menu():
    garis()
    print(Fore.CYAN + Style.BRIGHT + "        KALKULATOR MULTI-ARGUMENT")
    garis()
    for k, (nama, _) in OPERASI.items():
        print(f" {Fore.YELLOW}{k}. {Style.RESET_ALL}{nama}")
    print(f" {Fore.YELLOW}0. {Style.RESET_ALL}Keluar")
    garis()
    
def input_angka(banyak=False):
    if banyak:
        print(Fore.GREEN + "Masukkan angka (pisahkan spasi, atau ketik q untuk batal):")
    else:
        print(Fore.GREEN + "Masukkan dua angka (pisahkan spasi, atau ketik q untuk batal):")  
    
    s = input(">> ").strip()
    if s.lower() == "q":
        return None
    try:
        angka_list = list(map(float, s.split()))
        if len(angka_list) < 2:
            print(Fore.RED + "Error: Masukkan minimal dua angka!\n")
            return None
        return angka_list
    except ValueError:
        print(Fore.RED + "Error: Input harus berupa angka!\n")
        return None

while True:
    tampil_menu()
    pilihan = input(Fore.CYAN + "Masukkan pilihan: ")
    
    if pilihan == '0':
        print(Fore.MAGENTA + "Terima kasih! Anda keluar dari kalkulator.")
        break
    
    if pilihan not in OPERASI:
        print(Fore.RED + "Pilihan tidak valid, coba lagi.\n")
        continue
    
    nama, fungsi = OPERASI[pilihan]
    if pilihan == "6":  # pangkat → hanya 2 angka
        angka_list = input_angka(banyak=False)
        if not angka_list: 
            continue
        if len(angka_list) != 2:
            print(Fore.RED + "Pangkat hanya bisa untuk 2 angka!\n")
            continue
        hasil = fungsi(*angka_list)
    else:
        angka_list = input_angka(banyak=True)
        if not angka_list:
            continue
        hasil = fungsi(*angka_list)
    
    # Cetak hasil lebih natural
    operator = {
        "1": "+",
        "2": "-",
        "3": "×",
        "4": "÷",
        "5": "%",
        "6": "^"
    }[pilihan]

    ekspresi = f" {operator} ".join(str(int(x) if x.is_integer() else x) for x in angka_list)
    print(Fore.GREEN + f"\n>> {ekspresi} = {hasil}\n")
