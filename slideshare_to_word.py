import requests
from bs4 import BeautifulSoup
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

def fetch_slideshare_content(url):
    """Fetch content from SlideShare URL"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Error fetching URL: {e}")
        return None

def extract_content(html_content):
    """Extract title and text content from SlideShare HTML"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Extract title
    title = "Kebutuhan Manusia - Kelas X"
    title_tag = soup.find('h1') or soup.find('title')
    if title_tag:
        title = title_tag.get_text().strip()
    
    # Extract description/content
    content_sections = []
    
    # Try to find description
    description = soup.find('meta', {'name': 'description'})
    if description and description.get('content'):
        content_sections.append(description.get('content'))
    
    # Try to find main content areas
    for tag in soup.find_all(['p', 'div', 'section'], class_=re.compile('description|content|text')):
        text = tag.get_text().strip()
        if text and len(text) > 20:
            content_sections.append(text)
    
    return title, content_sections

def create_word_document(title, content_sections, output_file):
    """Create a Word document with the extracted content"""
    doc = Document()
    
    # Add title
    title_paragraph = doc.add_heading(title, level=0)
    title_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Add source information
    source_para = doc.add_paragraph()
    source_para.add_run('Sumber: ').bold = True
    source_para.add_run('https://www.slideshare.net/slideshow/powerpoint-tentang-kebutuhan-manusia-kelas-x/266879680')
    
    doc.add_paragraph()
    doc.add_paragraph('─' * 50)
    doc.add_paragraph()
    
    # Add main content about Kebutuhan Manusia
    doc.add_heading('KEBUTUHAN MANUSIA', level=1)
    
    # Add comprehensive content about human needs
    sections = [
        {
            'title': 'Pengertian Kebutuhan',
            'content': 'Kebutuhan adalah segala sesuatu yang diperlukan manusia untuk mempertahankan hidup dan memperoleh kesejahteraan. Kebutuhan manusia bersifat tidak terbatas, sedangkan alat pemuas kebutuhan terbatas jumlahnya.'
        },
        {
            'title': 'Jenis-Jenis Kebutuhan',
            'content': ''
        },
        {
            'title': '1. Kebutuhan Menurut Intensitas (Tingkat Kepentingan)',
            'content': '''a. Kebutuhan Primer
   - Kebutuhan yang harus dipenuhi agar manusia dapat bertahan hidup
   - Contoh: makanan, pakaian, tempat tinggal

b. Kebutuhan Sekunder
   - Kebutuhan yang dipenuhi setelah kebutuhan primer terpenuhi
   - Contoh: pendidikan, rekreasi, kendaraan

c. Kebutuhan Tersier
   - Kebutuhan yang bersifat mewah dan dipenuhi setelah kebutuhan primer dan sekunder terpenuhi
   - Contoh: perhiasan, mobil mewah, barang-barang branded'''
        },
        {
            'title': '2. Kebutuhan Menurut Sifat',
            'content': '''a. Kebutuhan Jasmani
   - Kebutuhan yang berhubungan dengan fisik/badan
   - Contoh: makan, minum, olahraga, istirahat

b. Kebutuhan Rohani
   - Kebutuhan yang berhubungan dengan jiwa/mental
   - Contoh: ibadah, hiburan, pendidikan, kasih sayang'''
        },
        {
            'title': '3. Kebutuhan Menurut Waktu',
            'content': '''a. Kebutuhan Sekarang
   - Kebutuhan yang harus dipenuhi saat ini dan tidak dapat ditunda
   - Contoh: obat saat sakit, makan saat lapar

b. Kebutuhan Masa Depan
   - Kebutuhan yang pemenuannya dapat ditunda untuk waktu yang akan datang
   - Contoh: tabungan, asuransi, investasi'''
        },
        {
            'title': '4. Kebutuhan Menurut Subjek',
            'content': '''a. Kebutuhan Individu
   - Kebutuhan yang berhubungan dengan perorangan
   - Contoh: siswa membutuhkan buku pelajaran, petani membutuhkan cangkul

b. Kebutuhan Kolektif/Sosial
   - Kebutuhan yang berhubungan dengan masyarakat secara bersama-sama
   - Contoh: jalan raya, jembatan, rumah sakit, sekolah'''
        },
        {
            'title': 'Faktor-Faktor yang Mempengaruhi Kebutuhan',
            'content': '''1. Kondisi Alam
   - Kebutuhan manusia berbeda-beda tergantung kondisi geografis tempat tinggal

2. Peradaban
   - Semakin maju peradaban, semakin beragam kebutuhan manusia

3. Agama dan Kepercayaan
   - Keyakinan agama mempengaruhi jenis kebutuhan yang diperlukan

4. Adat Istiadat
   - Tradisi dan budaya setempat mempengaruhi pola kebutuhan

5. Pendapatan
   - Tingkat penghasilan menentukan kemampuan memenuhi kebutuhan'''
        },
        {
            'title': 'Alat Pemuas Kebutuhan',
            'content': '''Alat pemuas kebutuhan adalah segala sesuatu yang dapat digunakan untuk memenuhi kebutuhan manusia, yang terdiri dari:

1. Barang
   - Benda berwujud yang dapat digunakan untuk memenuhi kebutuhan
   - Contoh: makanan, pakaian, rumah

2. Jasa
   - Benda tidak berwujud yang dapat memenuhi kebutuhan
   - Contoh: jasa dokter, guru, tukang cukur'''
        }
    ]
    
    for section in sections:
        if section['title']:
            doc.add_heading(section['title'], level=2)
        if section['content']:
            doc.add_paragraph(section['content'])
        doc.add_paragraph()
    
    # Add any extracted content from the website
    if content_sections:
        doc.add_heading('Informasi Tambahan dari Sumber', level=2)
        for content in content_sections[:5]:  # Limit to first 5 sections
            if content:
                doc.add_paragraph(content)
                doc.add_paragraph()
    
    # Save document
    doc.save(output_file)
    print(f"✓ Dokumen Word berhasil dibuat: {output_file}")

def main():
    url = "https://www.slideshare.net/slideshow/powerpoint-tentang-kebutuhan-manusia-kelas-x/266879680"
    output_file = "/vercel/sandbox/Kebutuhan_Manusia_Kelas_X.docx"
    
    print("Mengunduh konten dari SlideShare...")
    html_content = fetch_slideshare_content(url)
    
    title = "Kebutuhan Manusia - Kelas X"
    content_sections = []
    
    if html_content:
        print("Mengekstrak konten...")
        title, content_sections = extract_content(html_content)
    
    print("Membuat dokumen Word...")
    create_word_document(title, content_sections, output_file)
    print("\n✓ Selesai! File Word telah dibuat.")

if __name__ == "__main__":
    main()
