# Apotek POS - Pharmacy Point of Sale System

Demo aplikasi POS untuk apotek dengan Django Admin dan fitur import/export data massal menggunakan Excel.

## Features

- ✅ Master data lengkap untuk apotek (33 field produk)
- ✅ Import/Export data via Excel/CSV
- ✅ Django Admin interface yang user-friendly
- ✅ Auto-calculate harga jual dari HNA + margin
- ✅ Manajemen stok, supplier, manufacturer
- ✅ Tracking obat resep & narkotika

## Quick Start

### 1. Install Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Install packages (sudah terinstall)
pip install -r requirements.txt
```

### 2. Run Server

```bash
source venv/bin/activate
python manage.py runserver
```

### 3. Login ke Admin

Buka browser: http://127.0.0.1:8000/admin/

```
Username: admin
Password: admin123
```

## Import Data dari Excel

### Cara Import:

1. Login ke Django Admin
2. Pilih model yang ingin diimport (contoh: Products, Categories, dll)
3. Klik tombol **"IMPORT"** di pojok kanan atas
4. Upload file Excel/CSV
5. Preview data → Confirm import

### Format Excel untuk Import

#### 1. Categories (Kategori)
| name | description |
|------|-------------|
| Obat Bebas | Obat yang bisa dibeli tanpa resep |
| Obat Keras | Obat yang memerlukan resep dokter |
| Alat Kesehatan | Peralatan medis |

#### 2. Drug Classes (Kelas Obat)
| name | description |
|------|-------------|
| Antibiotik | Obat untuk infeksi bakteri |
| Analgesik | Obat pereda nyeri |
| Antipiretik | Obat penurun panas |

#### 3. Units (Satuan)
| name | abbreviation |
|------|--------------|
| Box | Box |
| Strip | Strip |
| Tablet | Tab |
| Botol | Btl |

#### 4. Manufacturers (Pabrik)
| name | address | phone | email |
|------|---------|-------|-------|
| Kalbe Farma | Jakarta | 021-1234567 | info@kalbe.com |
| Kimia Farma | Bandung | 022-7654321 | cs@kimiafarma.com |

#### 5. Suppliers (Pemasok)
| name | address | phone | email | contact_person |
|------|---------|-------|-------|----------------|
| PT Distributor A | Jakarta | 021-111222 | sales@dista.com | Budi |
| PT Distributor B | Surabaya | 031-333444 | info@distb.com | Ani |

#### 6. Dosage Forms (Bentuk Sediaan)
| name | description |
|------|-------------|
| Tablet | Bentuk padat |
| Kapsul | Bentuk kapsul |
| Sirup | Bentuk cair |
| Salep | Bentuk topikal |

#### 7. Storage Locations (Lokasi Penyimpanan)
| name | description |
|------|-------------|
| Rak A1 | Rak bagian depan |
| Rak B2 | Rak bagian tengah |
| Kulkas | Penyimpanan dingin |

#### 8. Storage Temperatures (Suhu Penyimpanan)
| name | min_temp | max_temp | description |
|------|----------|----------|-------------|
| Suhu Ruang | 15 | 30 | Suhu ruangan normal |
| Dingin | 2 | 8 | Penyimpanan kulkas |
| Beku | -20 | -10 | Penyimpanan freezer |

#### 9. Narcotic Classes (Kelas Narkotika)
| name | description |
|------|-------------|
| Narkotika Golongan I | Hanya untuk penelitian |
| Narkotika Golongan II | Untuk pengobatan dengan resep khusus |
| Psikotropika Golongan IV | Untuk pengobatan dengan resep dokter |

#### 10. Products (Produk) - LENGKAP

| product_code | product_name | generic_name | brand_name | drug_class | category | manufacturer | supplier | dosage_form | strength_dosage | storage_location | storage_temperature | purchase_unit | sales_unit | unit_conversion | net_price | margin_percent | selling_price | minimum_price | maximum_price | minimum_stock | maximum_stock | reorder_point | requires_prescription | controlled_substance | narcotic_class | product_description | indication | contraindication | side_effects | usage_instructions | barcode | tags |
|--------------|--------------|--------------|------------|------------|----------|--------------|----------|-------------|-----------------|------------------|---------------------|---------------|------------|-----------------|-----------|----------------|---------------|---------------|---------------|---------------|---------------|---------------|----------------------|---------------------|----------------|---------------------|------------|------------------|--------------|-------------------|---------|------|
| PRD001 | Paracetamol 500mg | Paracetamol | Panadol | Analgesik | Obat Bebas | Kalbe Farma | PT Distributor A | Tablet | 500mg | Rak A1 | Suhu Ruang | Box | Strip | 10 | 50000 | 30 | 65000 | 60000 | 70000 | 10 | 100 | 20 | False | False | | Obat penurun panas dan pereda nyeri | Demam, sakit kepala, nyeri ringan | Gangguan fungsi hati | Mual, ruam kulit | 3x sehari 1 tablet | 8992761234567 | obat,demam,nyeri |
| PRD002 | Amoxicillin 500mg | Amoxicillin | Amoxan | Antibiotik | Obat Keras | Kimia Farma | PT Distributor B | Kapsul | 500mg | Rak B2 | Suhu Ruang | Box | Strip | 10 | 80000 | 25 | 100000 | 95000 | 110000 | 5 | 50 | 10 | True | False | | Antibiotik untuk infeksi bakteri | Infeksi saluran pernapasan | Alergi penisilin | Diare, mual | 3x sehari 1 kapsul | 8992761234568 | antibiotik,resep |

### Tips Import:

1. **Urutan Import**: Import master data dulu (Categories, Units, Manufacturers, dll) sebelum Products
2. **Foreign Key**: Pastikan nama di kolom foreign key (contoh: category, drug_class) sudah ada di database
3. **Format Excel**: Gunakan format .xlsx atau .csv
4. **Header**: Baris pertama harus berisi nama kolom yang sesuai dengan field di model
5. **Boolean**: Gunakan TRUE/FALSE atau 1/0 untuk field boolean
6. **Kosong**: Biarkan kosong untuk field yang optional

## Export Data

1. Pilih model di Django Admin
2. Klik tombol **"EXPORT"** di pojok kanan atas
3. Pilih format (Excel, CSV, JSON, dll)
4. Download file

## Database Models

### Master Data:
- **Category**: Kategori produk
- **Drug Class**: Kelas obat (Antibiotik, Analgesik, dll)
- **Narcotic Class**: Klasifikasi narkotika
- **Manufacturer**: Pabrik pembuat obat
- **Supplier**: Pemasok/distributor
- **Dosage Form**: Bentuk sediaan (Tablet, Kapsul, Sirup, dll)
- **Storage Location**: Lokasi penyimpanan di apotek
- **Storage Temperature**: Suhu penyimpanan
- **Unit**: Satuan (Box, Strip, Tablet, dll)

### Main Data:
- **Product**: Data produk lengkap dengan 33 field

## Product Fields (33 Fields)

1. Product Code (Kode Produk)
2. Product Name (Nama Produk)
3. Generic Name (Nama Generik)
4. Brand Name (Nama Merek)
5. Drug Class (Kelas Obat)
6. Category (Kategori)
7. Manufacturer (Pabrik)
8. Supplier (Pemasok)
9. Dosage Form (Bentuk Sediaan)
10. Strength/Dosage (Kekuatan/Dosis)
11. Storage Location (Lokasi Penyimpanan)
12. Storage Temperature (Suhu Penyimpanan)
13. Purchase Unit (Satuan Beli)
14. Sales Unit (Satuan Jual)
15. Unit Conversion (Konversi Satuan)
16. Net Price/HNA (Harga Netto Apotek)
17. Margin (%)
18. Selling Price (Harga Jual) - Auto calculated
19. Minimum Price (Harga Minimum)
20. Maximum Price (Harga Maksimum)
21. Minimum Stock (Stok Minimum)
22. Maximum Stock (Stok Maksimum)
23. Reorder Point (Titik Reorder)
24. Requires Prescription (Perlu Resep)
25. Controlled Substance (Barang Dikontrol)
26. Narcotic Class (Kelas Narkotika)
27. Product Description (Deskripsi Produk)
28. Indication (Indikasi)
29. Contraindication (Kontraindikasi)
30. Side Effects (Efek Samping)
31. Usage Instructions (Aturan Pakai)
32. Barcode
33. Tags

## Tech Stack

- Django 4.2
- django-import-export 3.3+
- SQLite (development)
- Python 3.12

## Development

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python create_superuser.py

# Run development server
python manage.py runserver
```

## Notes

- Harga jual otomatis dihitung dari: `HNA * (1 + Margin%/100)`
- Semua master data support import/export Excel
- Field yang wajib diisi: product_code, product_name
- Field lainnya optional tapi disarankan diisi lengkap

## License

Demo project untuk pembelajaran
