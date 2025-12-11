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

### Product Data:
- **Product**: Data produk lengkap dengan 33 field

### Inventory Management (Stock Control):
- **Purchase Order**: Pemesanan barang ke supplier
- **Purchase Order Item**: Detail item dalam PO
- **Stock In**: Penerimaan barang dari supplier
- **Stock In Item**: Detail barang yang diterima (dengan batch & expired date)
- **Stock Batch**: Tracking batch & expired date per produk
- **Stock Opname**: Stock taking / cek fisik stok
- **Stock Opname Item**: Detail hasil stock opname
- **Stock Adjustment**: Koreksi stok (rusak, kadaluarsa, hilang, dll)
- **Current Stock**: Summary stok real-time per produk

### Sales & Transactions:
- **Customer**: Data pelanggan (Regular, Member, Insurance)
- **Sale**: Transaksi penjualan dengan auto stock update
- **Sale Item**: Detail item penjualan (FIFO batch selection)
- **Prescription**: Resep dokter dengan approval workflow
- **Prescription Item**: Detail obat dalam resep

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

## 📋 Documentation

### 🔄 [WORKFLOW.md](WORKFLOW.md) - Complete Business Process
- Step-by-step workflow diagrams
- Best practices & DO's/DON'Ts
- Quick reference guide
- Troubleshooting common issues

### 🔗 [INTEGRATION.md](INTEGRATION.md) - Module Integration
- System architecture & data flow
- Auto-integration features
- Module dependencies
- FIFO implementation
- Permission integration
- Performance optimization

## Tech Stack

- Django 4.2
- django-unfold 0.72+ (Modern Admin UI with Sidebar)
- django-import-export 3.3+
- SQLite (development)
- Python 3.12

## UI Features

### Modern Admin Interface (Unfold)
- 🎨 Ultra-modern Material Design
- 📱 Fully responsive & mobile-friendly
- 🎯 **Clean sidebar navigation** (collapsible sections)
- 🔍 Search in sidebar
- 📊 Material Design icons
- ⚡ Fast & compact layout
- 🌙 Dark mode support
- 📋 Tabs for related models

### Sidebar Navigation (Collapsible)
- 🏠 **Dashboard** - Main dashboard
- 📦 **Master Data** - Products, Suppliers, Categories, Manufacturers
- 🏭 **Inventory** - Current Stock, PO, Stock In, Batches, Opname, Adjustments
- 💰 **Sales** - Sales, Customers, Prescriptions
- 👥 **Users & Access** - Users, Groups, Profiles

### Compact & Clean Design
- Reduced spacing for better data density
- Sticky submit buttons at top
- Compact tables and forms
- Better use of screen space
- Professional look & feel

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


## Sales & Transaction Features

### Customer Management
- 3 tipe customer: Regular, Member, Insurance
- Auto-generate customer code
- Member points system (1 point per Rp 10,000)
- Insurance tracking

### Sales Transaction
- Auto-generate invoice number (INV-YYYYMMDD-XXX)
- Multiple payment methods (Cash, Debit, Credit, QRIS, Transfer, Insurance)
- Auto-fill selling price dari product
- Auto-select batch (FIFO - First In First Out)
- Auto calculate change amount
- Link to prescription (optional)

### FIFO (First In First Out)
- Otomatis pilih batch dengan expired date paling dekat
- Prioritas: Oldest expired date first
- Prevent expired stock dari terjual
- Optimal stock rotation

### Prescription Management
- Auto-generate prescription number (RX-YYYYMMDD-XXX)
- Workflow: Pending → Approved → Dispensed
- Apoteker approval required
- Link to doctor & diagnosis
- Dosage instructions per item
- Auto-create sale from prescription

### Auto Stock Update
- Complete sale → Auto reduce stock (FIFO)
- Cancel sale → Auto restore stock
- Update current stock real-time
- Member points auto calculate

## Inventory Management Features

### Purchase Order (PO)
- Buat PO ke supplier
- Status: Draft → Submitted → Approved → Received → Cancelled
- Auto calculate subtotal, discount, tax, total
- Track received quantity per item

### Stock In (Penerimaan Barang)
- Terima barang dari supplier (bisa dari PO atau langsung)
- Input batch number & expired date per item
- Auto create stock batch saat status completed
- Link ke invoice supplier

### Stock Batch Management
- Track setiap batch dengan expired date
- Alert expired & near expiry (30, 90 hari)
- FIFO (First In First Out) ready
- Color coded expiry status

### Stock Opname
- Stock taking / cek fisik stok
- Compare system qty vs physical qty
- Auto calculate difference
- Generate adjustment dari hasil opname

### Stock Adjustment
- Koreksi stok masuk/keluar
- Reason: Damaged, Expired, Lost, Found, Return, Opname, Other
- Auto update stock batch quantity
- Audit trail lengkap

### Current Stock Summary
- Real-time stock per produk
- Total quantity & batches
- Expired & near expiry quantity
- Stock status: Out of Stock, Low Stock, OK, Overstock
- Alert berdasarkan minimum/maximum stock

## Inventory Workflow

1. **Pembelian**:
   - Buat Purchase Order → Submit → Approve
   - Supplier kirim barang
   - Buat Stock In → Input batch & expired date → Complete
   - Stock otomatis bertambah

2. **Stock Opname**:
   - Buat Stock Opname → Input physical count
   - System compare dengan qty di sistem
   - Generate Stock Adjustment untuk selisih

3. **Adjustment**:
   - Barang rusak/kadaluarsa → Stock Adjustment (Out)
   - Barang ketemu → Stock Adjustment (In)
   - Auto update stock batch

4. **Monitoring**:
   - Cek Current Stock untuk lihat stok real-time
   - Monitor expired & near expiry di Stock Batches
   - Alert low stock & overstock

## Smart Features (User-Friendly)

### 🤖 Auto-Generate Nomor
- **PO Number**: Auto `PO-YYYYMMDD-001`
- **Receipt Number**: Auto `RCV-YYYYMMDD-001`
- **Opname Number**: Auto `OPN-YYYYMMDD-001`
- **Adjustment Number**: Auto `ADJ-YYYYMMDD-001`
- **Batch Number**: Auto `BATCH-YYYYMMDD-PRODUCTCODE`

### ⚡ Quick Actions (One-Click)
- **Purchase Order**: Submit, Approve, Cancel
- **Stock In**: Complete & Update Stock, Cancel
- **Stock Opname**: Complete & Create Adjustments

### 🎯 Smart Auto-Fill
- **Unit Price**: Auto-fill dari product net price
- **Expected Date**: Auto 7 hari dari PO date
- **Expired Date**: Default 2 tahun dari hari ini
- **System Quantity**: Auto-fill dari current stock saat opname
- **Batch Number**: Auto-generate jika kosong

### 🎨 Visual Indicators
- **Status Badges**: Color-coded (Draft, Submitted, Approved, dll)
- **Expiry Alerts**: 
  - 🔴 EXPIRED (merah)
  - 🟠 30 days (orange)
  - 🟡 90 days (kuning)
  - 🟢 OK (hijau)
- **Stock Status**:
  - 🔴 OUT OF STOCK
  - 🟠 LOW STOCK
  - 🔵 OVERSTOCK
  - 🟢 OK

### 📊 Bulk Operations
- Submit multiple POs sekaligus
- Approve multiple POs sekaligus
- Complete multiple Stock Ins sekaligus
- Refresh multiple stocks sekaligus

### 🔔 Auto Updates
- Stock batch otomatis dibuat saat Stock In completed
- Current stock otomatis update saat adjustment
- PO status otomatis jadi "Received" saat Stock In completed
- Total harga otomatis calculate

## User Roles & Permissions

### 5 Role Utama:

#### 1. 👑 Admin/Owner
- **Full access** ke semua fitur
- Manage users & roles
- View semua reports
- **Login**: `admin / admin123`

#### 2. 💊 Apoteker
- Manage products (add, edit, view)
- Full inventory management (PO, Stock In, Opname, Adjustment)
- Approve prescriptions (future)
- View stock & reports
- **Login**: `apoteker / apoteker123`

#### 3. 💰 Kasir
- Sales transactions (future)
- View products & prices
- View current stock
- Cannot edit products or inventory
- **Login**: `kasir / kasir123`

#### 4. 📦 Staff Gudang
- Receive goods (Stock In)
- Stock opname & adjustments
- View & manage stock batches
- View PO (cannot create/edit)
- **Login**: `gudang / gudang123`

#### 5. 🛒 Staff Purchasing
- Create & manage Purchase Orders
- Manage suppliers
- View stock levels
- Cannot receive goods
- **Login**: `purchasing / purchasing123`

### Permission Matrix

| Feature | Admin | Apoteker | Kasir | Gudang | Purchasing |
|---------|-------|----------|-------|--------|------------|
| Products (Add/Edit) | ✅ | ✅ | ❌ | ❌ | ❌ |
| Products (View) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Purchase Order | ✅ | ✅ | ❌ | View | ✅ |
| Stock In | ✅ | ✅ | ❌ | ✅ | ❌ |
| Stock Opname | ✅ | ✅ | ❌ | ✅ | ❌ |
| Stock Adjustment | ✅ | ✅ | ❌ | ✅ | ❌ |
| Current Stock | ✅ | ✅ | ✅ | ✅ | ✅ |
| Suppliers | ✅ | View | ❌ | ❌ | ✅ |
| Sales | ✅ | ✅ | ✅ | ❌ | ❌ |
| Customers | ✅ | ✅ | ✅ | ❌ | ❌ |
| Prescriptions | ✅ | ✅ (Approve) | View | ❌ | ❌ |
| Users & Roles | ✅ | ❌ | ❌ | ❌ | ❌ |

## Management Commands

```bash
# Setup roles and permissions
python manage.py setup_roles

# Create demo users
python manage.py create_demo_users

# Update stock untuk semua produk
python manage.py update_all_stock
```
# django-demo-farm
