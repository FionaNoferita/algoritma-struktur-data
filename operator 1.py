perusahaan = 'Microsoft'
list_pulau = ['Jawa', 'Sumatra', 'Sulawesi']

# ini adalah dictionary, insyaallah akan kita pelajari
# di pertemuan-pertemuan yang akan datang
mahasiswa = {
    'nama': 'Fiona Noferita',
    'asal': 'Lubuk Besar'
}

print(
    "Apakah 'c' ada di variabel perusahaan?",
    'c' in perusahaan
)

print(
    "Apakah 'z' tidak ada di variabel perusahaan?",
    'z' not in perusahaan
)

print(
    "Apakah 'Madura' tidak ada di variabel list_pulau?",
    'Madura' not in list_pulau
)

print(
    "Apakah atribut 'nama' ada di variabel mahasiswa?",
    'nama' in mahasiswa
)
