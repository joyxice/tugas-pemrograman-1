print('=================================================')
print('     FORM INPUT DATA UTAMA SMKN1 NET-WATCH')
print('=================================================')

nama_operator = input("Masukkan Nama Operator/Siswa : ")
nama_perangkat = input("Masukkan Nama Perangkat Jaringan: ")
ip_address = input("Masukkan Alamat IP (IP Address) : ")
jumlah_port = int(input("Masukkan Jumlah Port Router     : "))
kecepatan_link = float(input("Masukkan Kecepatan Bandwidth(Mbps): "))
status_aktif = True

print('\n')

print('--------------------------------------------------')
print('     HASIL INISIALISASI MONITORING JARINGAN')
print('--------------------------------------------------')

print(f'Operator Sistem : {nama_operator}')
print(f'Nama Perangkat  : {nama_perangkat}')
print(f'IP Address      : {ip_address}')
print(f'Total Port      : {jumlah_port}')
print(f'Bandwidth Rate  : {kecepatan_link}')
print(f'Status Monitor  : {status_aktif}')
print('==================================================')

print('\n')

print('[ANALISIS MEMORI SISTEM]')
print('Tipe data nama_operator : ', type(nama_operator))
print("Tipe data nama_operator :", type(nama_operator))
print("Tipe data jumlah_port    :", type(jumlah_port))
print("Tipe data kecepatan_link :", type(kecepatan_link))