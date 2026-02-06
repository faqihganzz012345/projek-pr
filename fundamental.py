data_mahasiswa = []

def tambah_data():
      
    print("\n--- TAMBAH DATA MAHASISWA ---")
    nim = input("Masukkan NIM: ")
    nama = input("Masukkan Nama: ")
    jurusan = input("Masukkan Jurusan: ")
    
    mahasiswa_baru = {'nim': nim, 'nama': nama, 'jurusan': jurusan}
    
    data_mahasiswa.append(mahasiswa_baru)
    print(f"Data mahasiswa {nama} berhasil ditambahkan!")

def tampilkan_data():
    
    print("\n--- DAFTAR DATA MAHASISWA ---")
    

    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
    else:

        for i, mhs in enumerate(data_mahasiswa, start=1):
            print(f"{i}. NIM: {mhs['nim']}, Nama: {mhs['nama']}, Jurusan: {mhs['jurusan']}")

def ubah_data():
    
    print("\n--- UBAH DATA MAHASISWA ---")
    tampilkan_data() 
    
    if not data_mahasiswa:
        return 
        
    nim_cari = input("Masukkan NIM mahasiswa yang ingin diubah: ")
    

    ditemukan = False
    for mhs in data_mahasiswa:
 
        if mhs['nim'] == nim_cari:
            ditemukan = True
            print(f"Data ditemukan: Nama: {mhs['nama']}, Jurusan: {mhs['jurusan']}")
            mhs['nama'] = input("Masukkan Nama baru: ")
            mhs['jurusan'] = input("Masukkan Jurusan baru: ")
            print("Data mahasiswa berhasil diubah!")
            break 
            

    if not ditemukan:
        print(f"Data dengan NIM '{nim_cari}' tidak ditemukan.")

def hapus_data():
   
    print("\n--- HAPUS DATA MAHASISWA ---")
    tampilkan_data()

    if not data_mahasiswa:
        return 
        
    nim_hapus = input("Masukkan NIM mahasiswa yang ingin dihapus: ")
    

    ditemukan = False
    for mhs in data_mahasiswa:

        if mhs['nim'] == nim_hapus:
            ditemukan = True
            konfirmasi = input(f"Apakah Anda yakin ingin menghapus data {mhs['nama']}? (y/n): ")
            if konfirmasi.lower() == 'y':
                data_mahasiswa.remove(mhs)
                print("Data mahasiswa berhasil dihapus!")
            else:
                print("Penghapusan dibatalkan.")
            break 
            

    if not ditemukan:
        print(f"Data dengan NIM '{nim_hapus}' tidak ditemukan.")


while True:
    print("\n========== MENU PROGRAM DATA MAHASISWA ==========")
    print("1. Tambah Data Mahasiswa")
    print("2. DAFTAR Data Mahasiswa")
    print("3. Ubah Data Mahasiswa")
    print("4. Hapus Data Mahasiswa")
    print("5. Keluar")
    print("==============================================")
    
    pilihan = input("Masukkan pilihan Anda (1-5): ")
    
    if pilihan == '1':
        tambah_data()
    elif pilihan == '2':
        tampilkan_data()
    elif pilihan == '3':
        ubah_data()
    elif pilihan == '4':
        hapus_data()
    elif pilihan == '5':
        print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
        break 
    else:
        print("Pilihan tidak valid. Silakan masukkan angka 1-5.")