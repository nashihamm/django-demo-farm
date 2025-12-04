import openpyxl
from openpyxl import Workbook

# 1. Categories
wb = Workbook()
ws = wb.active
ws.title = "Categories"
ws.append(['name', 'description'])
ws.append(['Obat Bebas', 'Obat yang bisa dibeli tanpa resep dokter'])
ws.append(['Obat Bebas Terbatas', 'Obat dengan tanda peringatan'])
ws.append(['Obat Keras', 'Obat yang memerlukan resep dokter'])
ws.append(['Alat Kesehatan', 'Peralatan dan alat medis'])
ws.append(['Suplemen', 'Vitamin dan suplemen kesehatan'])
ws.append(['Kosmetik', 'Produk perawatan dan kecantikan'])
wb.save('sample_data/01_categories.xlsx')
print('✓ Created 01_categories.xlsx')

# 2. Drug Classes
wb = Workbook()
ws = wb.active
ws.title = "Drug Classes"
ws.append(['name', 'description'])
ws.append(['Antibiotik', 'Obat untuk membunuh atau menghambat pertumbuhan bakteri'])
ws.append(['Analgesik', 'Obat pereda nyeri'])
ws.append(['Antipiretik', 'Obat penurun panas'])
ws.append(['Antiinflamasi', 'Obat anti peradangan'])
ws.append(['Antasida', 'Obat untuk mengatasi asam lambung'])
ws.append(['Antihistamin', 'Obat untuk alergi'])
ws.append(['Antidiabetes', 'Obat untuk diabetes'])
ws.append(['Antihipertensi', 'Obat untuk tekanan darah tinggi'])
wb.save('sample_data/02_drug_classes.xlsx')
print('✓ Created 02_drug_classes.xlsx')

# 3. Units
wb = Workbook()
ws = wb.active
ws.title = "Units"
ws.append(['name', 'abbreviation'])
ws.append(['Box', 'Box'])
ws.append(['Strip', 'Strip'])
ws.append(['Tablet', 'Tab'])
ws.append(['Kapsul', 'Kaps'])
ws.append(['Botol', 'Btl'])
ws.append(['Tube', 'Tube'])
ws.append(['Sachet', 'Sct'])
ws.append(['Ampul', 'Amp'])
ws.append(['Vial', 'Vial'])
ws.append(['Pieces', 'Pcs'])
wb.save('sample_data/03_units.xlsx')
print('✓ Created 03_units.xlsx')

# 4. Manufacturers
wb = Workbook()
ws = wb.active
ws.title = "Manufacturers"
ws.append(['name', 'address', 'phone', 'email'])
ws.append(['Kalbe Farma', 'Jakarta Timur', '021-8009009', 'info@kalbe.co.id'])
ws.append(['Kimia Farma', 'Bandung', '022-4200000', 'cs@kimiafarma.co.id'])
ws.append(['Dexa Medica', 'Palembang', '0711-376666', 'info@dexa-medica.com'])
ws.append(['Sanbe Farma', 'Bandung', '022-8782000', 'info@sanbe.co.id'])
ws.append(['Indofarma', 'Bekasi', '021-8832828', 'corporate@indofarma.id'])
ws.append(['Tempo Scan Pacific', 'Jakarta', '021-5795-8888', 'info@thetempogroup.com'])
wb.save('sample_data/04_manufacturers.xlsx')
print('✓ Created 04_manufacturers.xlsx')

# 5. Suppliers
wb = Workbook()
ws = wb.active
ws.title = "Suppliers"
ws.append(['name', 'address', 'phone', 'email', 'contact_person'])
ws.append(['PT Anugrah Pharmindo Lestari', 'Jakarta Pusat', '021-3456789', 'sales@apl.co.id', 'Budi Santoso'])
ws.append(['PT Enseval Putera Megatrading', 'Jakarta Utara', '021-6543210', 'info@enseval.com', 'Siti Nurhaliza'])
ws.append(['PT Kimia Farma Trading', 'Bandung', '022-7654321', 'trading@kimiafarma.co.id', 'Ahmad Yani'])
ws.append(['PT Rajawali Nusindo', 'Surabaya', '031-1234567', 'sales@rajawali.co.id', 'Dewi Lestari'])
wb.save('sample_data/05_suppliers.xlsx')
print('✓ Created 05_suppliers.xlsx')

# 6. Dosage Forms
wb = Workbook()
ws = wb.active
ws.title = "Dosage Forms"
ws.append(['name', 'description'])
ws.append(['Tablet', 'Sediaan padat berbentuk tablet'])
ws.append(['Kapsul', 'Sediaan dalam bentuk kapsul'])
ws.append(['Sirup', 'Sediaan cair manis'])
ws.append(['Suspensi', 'Sediaan cair dengan partikel tersuspensi'])
ws.append(['Salep', 'Sediaan semi padat untuk kulit'])
ws.append(['Krim', 'Sediaan semi padat lebih ringan dari salep'])
ws.append(['Gel', 'Sediaan semi padat transparan'])
ws.append(['Injeksi', 'Sediaan untuk disuntikkan'])
ws.append(['Tetes', 'Sediaan cair dalam bentuk tetes'])
ws.append(['Suppositoria', 'Sediaan padat untuk dimasukkan ke dalam tubuh'])
wb.save('sample_data/06_dosage_forms.xlsx')
print('✓ Created 06_dosage_forms.xlsx')

# 7. Storage Locations
wb = Workbook()
ws = wb.active
ws.title = "Storage Locations"
ws.append(['name', 'description'])
ws.append(['Rak A1', 'Rak bagian depan kiri'])
ws.append(['Rak A2', 'Rak bagian depan kanan'])
ws.append(['Rak B1', 'Rak bagian tengah kiri'])
ws.append(['Rak B2', 'Rak bagian tengah kanan'])
ws.append(['Rak C1', 'Rak bagian belakang kiri'])
ws.append(['Rak C2', 'Rak bagian belakang kanan'])
ws.append(['Kulkas', 'Penyimpanan suhu dingin'])
ws.append(['Lemari Narkotika', 'Lemari khusus obat narkotika'])
ws.append(['Etalase', 'Display produk di etalase'])
ws.append(['Gudang', 'Penyimpanan stok di gudang'])
wb.save('sample_data/07_storage_locations.xlsx')
print('✓ Created 07_storage_locations.xlsx')

# 8. Storage Temperatures
wb = Workbook()
ws = wb.active
ws.title = "Storage Temperatures"
ws.append(['name', 'min_temp', 'max_temp', 'description'])
ws.append(['Suhu Ruang', 15, 30, 'Penyimpanan pada suhu ruangan normal'])
ws.append(['Sejuk', 8, 15, 'Penyimpanan pada tempat sejuk'])
ws.append(['Dingin', 2, 8, 'Penyimpanan dalam kulkas'])
ws.append(['Beku', -20, -10, 'Penyimpanan dalam freezer'])
wb.save('sample_data/08_storage_temperatures.xlsx')
print('✓ Created 08_storage_temperatures.xlsx')

# 9. Narcotic Classes
wb = Workbook()
ws = wb.active
ws.title = "Narcotic Classes"
ws.append(['name', 'description'])
ws.append(['Narkotika Golongan I', 'Hanya dapat digunakan untuk kepentingan ilmu pengetahuan'])
ws.append(['Narkotika Golongan II', 'Berkhasiat untuk pengobatan dengan pengawasan ketat'])
ws.append(['Narkotika Golongan III', 'Berkhasiat untuk pengobatan dan banyak digunakan dalam terapi'])
ws.append(['Psikotropika Golongan I', 'Hanya dapat digunakan untuk kepentingan ilmu pengetahuan'])
ws.append(['Psikotropika Golongan II', 'Berkhasiat untuk pengobatan dengan pengawasan ketat'])
ws.append(['Psikotropika Golongan III', 'Berkhasiat untuk pengobatan dan banyak digunakan dalam terapi'])
ws.append(['Psikotropika Golongan IV', 'Berkhasiat untuk pengobatan dan sangat luas digunakan dalam terapi'])
wb.save('sample_data/09_narcotic_classes.xlsx')
print('✓ Created 09_narcotic_classes.xlsx')

# 10. Products
wb = Workbook()
ws = wb.active
ws.title = "Products"
ws.append([
    'product_code', 'product_name', 'generic_name', 'brand_name', 'drug_class', 'category',
    'manufacturer', 'supplier', 'dosage_form', 'strength_dosage', 'storage_location',
    'storage_temperature', 'purchase_unit', 'sales_unit', 'unit_conversion', 'net_price',
    'margin_percent', 'selling_price', 'minimum_price', 'maximum_price', 'minimum_stock',
    'maximum_stock', 'reorder_point', 'requires_prescription', 'controlled_substance',
    'narcotic_class', 'product_description', 'indication', 'contraindication', 'side_effects',
    'usage_instructions', 'barcode', 'tags'
])

ws.append([
    'PRD001', 'Paracetamol 500mg', 'Paracetamol', 'Panadol', 'Analgesik', 'Obat Bebas',
    'Kalbe Farma', 'PT Anugrah Pharmindo Lestari', 'Tablet', '500mg', 'Rak A1',
    'Suhu Ruang', 'Box', 'Strip', 10, 50000, 30, 65000, 60000, 70000, 10, 100, 20,
    False, False, '', 'Obat penurun panas dan pereda nyeri', 'Demam dan nyeri ringan hingga sedang',
    'Gangguan fungsi hati berat', 'Mual dan ruam kulit', '3 kali sehari 1 tablet sesudah makan',
    '8992761234567', 'obat,demam,nyeri,paracetamol'
])

ws.append([
    'PRD002', 'Amoxicillin 500mg', 'Amoxicillin', 'Amoxan', 'Antibiotik', 'Obat Keras',
    'Kimia Farma', 'PT Enseval Putera Megatrading', 'Kapsul', '500mg', 'Rak B1',
    'Suhu Ruang', 'Box', 'Strip', 10, 80000, 25, 100000, 95000, 110000, 5, 50, 10,
    True, False, '', 'Antibiotik golongan penisilin', 'Infeksi saluran pernapasan dan saluran kemih',
    'Alergi terhadap penisilin', 'Diare dan mual', '3 kali sehari 1 kapsul',
    '8992761234568', 'antibiotik,resep,infeksi'
])

ws.append([
    'PRD003', 'OBH Combi Batuk Flu', 'Paracetamol + Pseudoephedrine', 'OBH Combi', 'Antihistamin', 'Obat Bebas Terbatas',
    'Dexa Medica', 'PT Kimia Farma Trading', 'Sirup', '100ml', 'Rak A2',
    'Suhu Ruang', 'Box', 'Botol', 1, 35000, 35, 47250, 45000, 50000, 15, 80, 25,
    False, False, '', 'Obat batuk flu kombinasi', 'Meredakan batuk dan gejala flu',
    'Gangguan jantung berat', 'Mengantuk', '3 kali sehari 1 sendok makan',
    '8992761234569', 'batuk,flu,sirup'
])

ws.append([
    'PRD004', 'Vitamin C 1000mg', 'Ascorbic Acid', 'Redoxon', 'Analgesik', 'Suplemen',
    'Sanbe Farma', 'PT Anugrah Pharmindo Lestari', 'Tablet', '1000mg', 'Rak C1',
    'Suhu Ruang', 'Box', 'Strip', 10, 45000, 40, 63000, 60000, 70000, 20, 150, 30,
    False, False, '', 'Suplemen vitamin C dosis tinggi', 'Meningkatkan daya tahan tubuh',
    'Batu ginjal', 'Gangguan pencernaan ringan', '1 kali sehari 1 tablet',
    '8992761234570', 'vitamin,suplemen,imun'
])

ws.append([
    'PRD005', 'Antasida DOEN', 'Aluminium Hydroxide + Magnesium Hydroxide', 'Promag', 'Antasida', 'Obat Bebas',
    'Kalbe Farma', 'PT Rajawali Nusindo', 'Tablet', '', 'Rak A1',
    'Suhu Ruang', 'Box', 'Strip', 10, 25000, 35, 33750, 30000, 40000, 25, 200, 40,
    False, False, '', 'Obat untuk mengatasi kelebihan asam lambung', 'Maag dan kembung',
    'Gangguan ginjal', 'Konstipasi atau diare', '3-4 kali sehari 1-2 tablet',
    '8992761234571', 'maag,lambung,antasida'
])

wb.save('sample_data/10_products.xlsx')
print('✓ Created 10_products.xlsx')

print('\n✅ All Excel files generated successfully!')
print('\nUrutan import:')
print('1. 01_categories.xlsx')
print('2. 02_drug_classes.xlsx')
print('3. 03_units.xlsx')
print('4. 04_manufacturers.xlsx')
print('5. 05_suppliers.xlsx')
print('6. 06_dosage_forms.xlsx')
print('7. 07_storage_locations.xlsx')
print('8. 08_storage_temperatures.xlsx')
print('9. 09_narcotic_classes.xlsx')
print('10. 10_products.xlsx')
