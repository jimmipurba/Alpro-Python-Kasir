"""
Script to create a Word document from PowerPoint content about Human Needs
Since python-docx is not available, this will create an HTML file that can be opened in Word
"""

html_content = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kebutuhan Manusia - Kelas X</title>
    <style>
        body {
            font-family: 'Calibri', 'Arial', sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            color: #333;
        }
        h1 {
            color: #2c3e50;
            text-align: center;
            font-size: 28px;
            margin-bottom: 10px;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #2980b9;
            font-size: 22px;
            margin-top: 30px;
            margin-bottom: 15px;
            border-left: 5px solid #3498db;
            padding-left: 15px;
        }
        h3 {
            color: #34495e;
            font-size: 18px;
            margin-top: 20px;
            margin-bottom: 10px;
        }
        p {
            margin: 10px 0;
            text-align: justify;
        }
        ul {
            margin: 10px 0;
            padding-left: 30px;
        }
        li {
            margin: 8px 0;
        }
        .author {
            text-align: center;
            font-style: italic;
            color: #7f8c8d;
            margin-bottom: 30px;
        }
        .definition {
            background-color: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
        }
        .example {
            background-color: #e8f5e9;
            padding: 10px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .section {
            margin-bottom: 30px;
            page-break-inside: avoid;
        }
        strong {
            color: #2c3e50;
        }
        .footer {
            text-align: center;
            margin-top: 50px;
            padding-top: 20px;
            border-top: 2px solid #bdc3c7;
            color: #7f8c8d;
        }
    </style>
</head>
<body>
    <h1>KEBUTUHAN MANUSIA</h1>
    <p class="author">Oleh: Yova Miranda Putri<br>Kelas X</p>

    <div class="section">
        <h2>PENGERTIAN KEBUTUHAN</h2>
        <div class="definition">
            <p><strong>Kebutuhan</strong> adalah segala sesuatu yang diperlukan manusia untuk kelangsungan hidupnya. Kebutuhan manusia bersifat tidak terbatas karena sesuai kodratnya bahwa manusia tidak pernah merasa puas.</p>
        </div>
    </div>

    <div class="section">
        <h2>JENIS-JENIS KEBUTUHAN</h2>
        
        <h3>1. Menurut Intensitas</h3>
        
        <p><strong>a. Kebutuhan Primer (Kebutuhan Pokok)</strong></p>
        <p>Kebutuhan yang utama dan tidak dapat ditinggalkan.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Makanan</li>
                <li>Tempat tinggal</li>
                <li>Pakaian</li>
            </ul>
        </div>

        <p><strong>b. Kebutuhan Sekunder (Kebutuhan Pelengkap)</strong></p>
        <p>Kebutuhan pelengkap untuk meningkatkan kenyamanan hidup.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Setelah memiliki tempat tinggal, diisi dengan meja, kursi, dan kipas angin</li>
                <li>Peralatan rumah tangga</li>
                <li>Alat elektronik</li>
            </ul>
        </div>

        <p><strong>c. Kebutuhan Tersier (Kebutuhan Mewah)</strong></p>
        <p>Kebutuhan mewah sebagai pemberi kepuasan dan prestise.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Mobil mewah</li>
                <li>Perhiasan</li>
                <li>Berlibur ke luar negeri</li>
            </ul>
        </div>
    </div>

    <div class="section">
        <h3>2. Menurut Waktunya</h3>
        
        <p><strong>a. Kebutuhan Sekarang</strong></p>
        <p>Kebutuhan yang bersifat mendesak dan harus dipenuhi saat ini.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Ketika sakit membutuhkan obat</li>
                <li>Ketika lapar membutuhkan makanan</li>
                <li>Ketika haus membutuhkan minuman</li>
            </ul>
        </div>

        <p><strong>b. Kebutuhan yang Akan Datang</strong></p>
        <p>Kebutuhan yang diperuntukkan untuk masa mendatang dan tidak mendesak.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Tabungan untuk pendidikan</li>
                <li>Asuransi kesehatan</li>
                <li>Dana pensiun</li>
            </ul>
        </div>
    </div>

    <div class="section">
        <h3>3. Menurut Subjeknya</h3>
        
        <p><strong>a. Kebutuhan Individu</strong></p>
        <p>Kebutuhan yang pemenuhannya bersifat perorangan.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Sebagai pelajar membutuhkan seragam sekolah dan buku</li>
                <li>Sebagai pekerja membutuhkan pakaian kerja</li>
                <li>Kebutuhan pribadi lainnya</li>
            </ul>
        </div>

        <p><strong>b. Kebutuhan Sosial</strong></p>
        <p>Kebutuhan yang diperuntukkan oleh banyak orang atau umum.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Tempat ibadah (masjid, gereja, pura, vihara)</li>
                <li>Jalan raya</li>
                <li>Rumah sakit</li>
                <li>Sekolah</li>
            </ul>
        </div>
    </div>

    <div class="section">
        <h3>4. Menurut Sifatnya</h3>
        
        <p><strong>a. Kebutuhan Jasmani (Fisik)</strong></p>
        <p>Kebutuhan yang berhubungan dengan fisik atau tubuh.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Pakaian</li>
                <li>Makanan dan minuman</li>
                <li>Olahraga</li>
                <li>Istirahat</li>
            </ul>
        </div>

        <p><strong>b. Kebutuhan Rohani (Spiritual)</strong></p>
        <p>Kebutuhan yang berhubungan dengan jiwa atau batin.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Ibadah</li>
                <li>Hiburan</li>
                <li>Pendidikan</li>
                <li>Kasih sayang</li>
            </ul>
        </div>
    </div>

    <div class="section">
        <h2>FAKTOR YANG MEMPENGARUHI KEBUTUHAN</h2>
        
        <h3>1. Kondisi Alam</h3>
        <p>Lingkungan tempat tinggal mempengaruhi jenis kebutuhan seseorang.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <p>Orang yang tinggal di Pagaralam biasanya menggunakan pakaian yang berbahan tebal untuk mengurangi hawa dingin yang dirasakannya, berbeda dengan orang di Palembang yang membutuhkan baju dengan bahan tipis agar tidak panas.</p>
        </div>

        <h3>2. Pekerjaan</h3>
        <p>Jenis pekerjaan menentukan kebutuhan khusus yang diperlukan.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Chef membutuhkan peralatan memasak</li>
                <li>Guru membutuhkan buku untuk bahan referensi</li>
                <li>Dokter membutuhkan peralatan medis</li>
                <li>Petani membutuhkan alat pertanian</li>
            </ul>
        </div>

        <h3>3. Hobi</h3>
        <p>Kegemaran atau hobi seseorang mempengaruhi kebutuhannya.</p>
        <div class="example">
            <p><strong>Contoh:</strong></p>
            <ul>
                <li>Bermain alat musik membutuhkan alat musik seperti gitar, piano, atau drum</li>
                <li>Hobi bermain game online membutuhkan PC atau smartphone yang memadai</li>
                <li>Hobi fotografi membutuhkan kamera dan peralatan pendukung</li>
                <li>Hobi olahraga membutuhkan peralatan olahraga tertentu</li>
            </ul>
        </div>
    </div>

    <div class="footer">
        <p><strong>--- Akhir Dokumen ---</strong></p>
        <p>Materi Pembelajaran Ekonomi - Kebutuhan Manusia</p>
    </div>
</body>
</html>
"""

# Write HTML file
with open('/vercel/sandbox/Kebutuhan_Manusia_Kelas_X.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✓ File HTML berhasil dibuat: Kebutuhan_Manusia_Kelas_X.html")
print("\nCara menggunakan:")
print("1. Buka file HTML dengan browser (Chrome, Firefox, Edge)")
print("2. Tekan Ctrl+P (Windows/Linux) atau Cmd+P (Mac)")
print("3. Pilih 'Save as PDF' atau 'Microsoft Print to PDF'")
print("4. Atau buka file HTML dengan Microsoft Word:")
print("   - Buka Microsoft Word")
print("   - File > Open > Pilih 'Kebutuhan_Manusia_Kelas_X.html'")
print("   - File > Save As > Pilih format '.docx'")
print("\nFile siap digunakan!")
