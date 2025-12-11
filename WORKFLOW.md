# 📋 Workflow Apotek POS

## 🔄 Complete Business Process Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│                         APOTEK POS WORKFLOW                          │
└─────────────────────────────────────────────────────────────────────┘

┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   MASTER     │────▶│  PURCHASING  │────▶│  WAREHOUSE   │────▶│    SALES     │
│     DATA     │     │   PROCESS    │     │   PROCESS    │     │   PROCESS    │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
```

---

## 1️⃣ MASTER DATA SETUP (Initial Setup)

**Role**: Admin / Apoteker

### Step 1: Setup Master Data
```
┌─────────────────────────────────────────────────────────────┐
│ 1. Categories          → Obat Bebas, Obat Keras, dll        │
│ 2. Drug Classes        → Antibiotik, Analgesik, dll         │
│ 3. Units               → Box, Strip, Tablet, dll            │
│ 4. Manufacturers       → Kalbe, Kimia Farma, dll            │
│ 5. Suppliers           → PT Distributor A, B, dll           │
│ 6. Dosage Forms        → Tablet, Kapsul, Sirup, dll         │
│ 7. Storage Locations   → Rak A1, Rak B2, Kulkas, dll        │
│ 8. Storage Temps       → Suhu Ruang, Dingin, dll            │
│ 9. Narcotic Classes    → Narkotika Gol I, II, III, dll      │
└─────────────────────────────────────────────────────────────┘
```

**How to**:
- Import via Excel (bulk) atau
- Input manual satu per satu
- File sample ada di folder `sample_data/`

### Step 2: Add Products
```
┌─────────────────────────────────────────────────────────────┐
│ Product Information (33 fields):                            │
│                                                              │
│ ✓ Basic Info: Code, Name, Generic, Brand                   │
│ ✓ Classification: Drug Class, Category                     │
│ ✓ Supplier: Manufacturer, Supplier                         │
│ ✓ Specification: Dosage Form, Strength                     │
│ ✓ Storage: Location, Temperature                           │
│ ✓ Units: Purchase Unit, Sales Unit, Conversion             │
│ ✓ Pricing: HNA, Margin %, Selling Price (auto)             │
│ ✓ Stock: Min, Max, Reorder Point                           │
│ ✓ Regulation: Prescription Required, Controlled            │
│ ✓ Details: Description, Indication, Side Effects           │
│ ✓ Identification: Barcode, Tags                            │
└─────────────────────────────────────────────────────────────┘
```

**How to**:
- Import via Excel untuk bulk products
- Harga jual otomatis calculate dari HNA + Margin

---

## 2️⃣ PURCHASING PROCESS

**Role**: Staff Purchasing → Apoteker (Approval) → Staff Gudang (Receive)

### Workflow Diagram:
```
START
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Check Stock Level                                   │
│ Role: Staff Purchasing                                      │
│                                                              │
│ • Buka "Current Stock"                                      │
│ • Filter by "LOW STOCK" atau "OUT OF STOCK"                │
│ • Identifikasi produk yang perlu dipesan                   │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: Create Purchase Order (PO)                          │
│ Role: Staff Purchasing                                      │
│ Status: DRAFT                                               │
│                                                             │
│ • Klik "Add Purchase Order"                                 │
│ • Pilih Supplier                                            │
│ • PO Number: AUTO (PO-YYYYMMDD-001)                         │
│ • Expected Date: AUTO (7 hari dari sekarang)                │
│ • Add Items:                                                │
│   - Pilih Product                                           │
│   - Input Quantity                                          │
│   - Unit Price: AUTO dari product net price                 │
│   - Total: AUTO calculate                                   │
│ • Save                                                      │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: Submit PO                                           │
│ Role: Staff Purchasing                                      │
│ Status: DRAFT → SUBMITTED                                   │
│                                                              │
│ • Review PO                                                 │
│ • Klik "Submit" (quick action)                             │
│ • PO dikirim ke Apoteker untuk approval                    │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: Approve PO                                          │
│ Role: Apoteker                                              │
│ Status: SUBMITTED → APPROVED                                │
│                                                              │
│ • Review PO yang submitted                                  │
│ • Check budget & necessity                                  │
│ • Klik "Approve" (quick action)                            │
│ • PO siap dikirim ke supplier                              │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: Send PO to Supplier                                │
│ Role: Staff Purchasing                                      │
│                                                              │
│ • Export PO (Excel/PDF)                                     │
│ • Kirim ke supplier via email/fax                          │
│ • Wait for delivery                                         │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
  (Lanjut ke WAREHOUSE PROCESS)
```

---

## 3️⃣ WAREHOUSE PROCESS

**Role**: Staff Gudang → Apoteker (Verification)

### Workflow Diagram:
```
START (Barang datang dari supplier)
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Create Stock In                                    │
│ Role: Staff Gudang                                          │
│ Status: DRAFT                                               │
│                                                              │
│ • Klik "Add Stock In"                                       │
│ • Receipt Number: AUTO (RCV-YYYYMMDD-001)                  │
│ • Link to PO (optional)                                     │
│ • Pilih Supplier                                            │
│ • Input Invoice Number                                      │
│ • Receipt Date: Today (default)                            │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: Add Items & Batch Info                             │
│ Role: Staff Gudang                                          │
│                                                              │
│ • Add Stock In Items:                                       │
│   - Pilih Product                                           │
│   - Batch Number: AUTO atau input manual                   │
│   - Expired Date: Input (penting!)                         │
│   - Quantity: Sesuai yang diterima                         │
│   - Unit Price: AUTO dari product net price                │
│   - Total: AUTO calculate                                  │
│                                                              │
│ • Cek fisik barang:                                         │
│   ✓ Kondisi kemasan                                        │
│   ✓ Batch number & expired date                           │
│   ✓ Quantity sesuai PO                                     │
│   ✓ Kualitas produk                                        │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: Complete Stock In                                  │
│ Role: Staff Gudang / Apoteker                              │
│ Status: DRAFT → COMPLETED                                   │
│                                                              │
│ • Review semua items                                        │
│ • Klik "Complete & Update Stock" (quick action)            │
│                                                              │
│ ⚡ AUTO PROCESS:                                            │
│   ✓ Create Stock Batch untuk setiap item                  │
│   ✓ Update Current Stock                                   │
│   ✓ Update PO status → RECEIVED (jika linked)             │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: Store Products                                     │
│ Role: Staff Gudang                                          │
│                                                              │
│ • Simpan produk sesuai Storage Location                    │
│ • Perhatikan Storage Temperature                           │
│ • Terapkan FIFO (First In First Out)                       │
│ • Label dengan batch & expired date                        │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
END (Stock ready for sales)
```

---

## 4️⃣ STOCK OPNAME PROCESS

**Role**: Staff Gudang → Apoteker (Verification)

### Workflow Diagram:
```
START (Scheduled: Monthly/Quarterly)
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Create Stock Opname                                │
│ Role: Staff Gudang                                          │
│ Status: DRAFT                                               │
│                                                              │
│ • Klik "Add Stock Opname"                                   │
│ • Opname Number: AUTO (OPN-YYYYMMDD-001)                   │
│ • Opname Date: Today (default)                             │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: Physical Count                                     │
│ Role: Staff Gudang                                          │
│                                                              │
│ • Add Opname Items:                                         │
│   - Pilih Product                                           │
│   - Pilih Batch (optional)                                  │
│   - System Quantity: AUTO dari current stock               │
│   - Physical Quantity: Input hasil hitung fisik           │
│   - Difference: AUTO calculate                             │
│                                                              │
│ • Hitung fisik per lokasi:                                  │
│   ✓ Rak A1, A2, B1, B2, dll                               │
│   ✓ Kulkas                                                 │
│   ✓ Lemari Narkotika                                       │
│   ✓ Gudang                                                 │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: Review Differences                                 │
│ Role: Apoteker                                              │
│                                                              │
│ • Review items dengan difference                            │
│ • Investigate penyebab selisih:                            │
│   - Kesalahan input?                                        │
│   - Barang rusak/hilang?                                   │
│   - Kesalahan hitung?                                      │
│ • Re-count jika perlu                                       │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: Complete Opname                                    │
│ Role: Apoteker                                              │
│ Status: DRAFT → COMPLETED                                   │
│                                                              │
│ • Klik "Complete & Create Adjustments" (quick action)      │
│                                                              │
│ ⚡ AUTO PROCESS:                                            │
│   ✓ Create Stock Adjustment untuk setiap difference       │
│   ✓ Update Stock Batch quantity                           │
│   ✓ Update Current Stock                                   │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
END (Stock corrected)
```

---

## 5️⃣ STOCK ADJUSTMENT PROCESS

**Role**: Staff Gudang / Apoteker

### Workflow Diagram:
```
START (Ada barang rusak/expired/hilang/ketemu)
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Identify Issue                                     │
│ Role: Staff Gudang                                          │
│                                                              │
│ Reasons:                                                    │
│ • 🔴 Damaged (Rusak)                                       │
│ • 🟠 Expired (Kadaluarsa)                                  │
│ • ⚫ Lost (Hilang)                                         │
│ • 🟢 Found (Ketemu)                                        │
│ • 🔵 Return (Retur dari customer)                         │
│ • 🟣 Opname (Dari stock opname)                           │
│ • ⚪ Other (Lainnya)                                       │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: Create Stock Adjustment                            │
│ Role: Staff Gudang / Apoteker                              │
│                                                              │
│ • Klik "Add Stock Adjustment"                               │
│ • Adjustment Number: AUTO (ADJ-YYYYMMDD-001)               │
│ • Adjustment Date: Today (default)                         │
│ • Adjustment Type:                                          │
│   - Stock In (↑) untuk barang ketemu/return                │
│   - Stock Out (↓) untuk rusak/expired/hilang              │
│ • Reason: Pilih alasan                                      │
│ • Pilih Product                                             │
│ • Pilih Batch (jika ada)                                    │
│ • Input Quantity                                            │
│ • Notes: Jelaskan detail                                    │
│ • Save                                                      │
│                                                              │
│ ⚡ AUTO PROCESS:                                            │
│   ✓ Update Stock Batch quantity                           │
│   ✓ Update Current Stock                                   │
└─────────────────────────────────────────────────────────────┘
  │
  ▼
END (Stock adjusted)
```

---

## 6️⃣ MONITORING & ALERTS

**Role**: All Staff

### Daily Monitoring:
```
┌─────────────────────────────────────────────────────────────┐
│ 1. CURRENT STOCK                                            │
│    • Check stock status                                     │
│    • 🔴 OUT OF STOCK → Order immediately                   │
│    • 🟠 LOW STOCK → Plan to order                          │
│    • 🔵 OVERSTOCK → Stop ordering                          │
│    • 🟢 OK → Normal                                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 2. STOCK BATCHES                                            │
│    • Check expiry status                                    │
│    • 🔴 EXPIRED → Remove/destroy                           │
│    • 🟠 30 days → Urgent sale/return                       │
│    • 🟡 90 days → Plan promotion                           │
│    • 🟢 OK → Normal                                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 3. PURCHASE ORDERS                                          │
│    • Track PO status                                        │
│    • Follow up with suppliers                               │
│    • Check expected delivery dates                          │
└─────────────────────────────────────────────────────────────┘
```

---

## 7️⃣ BEST PRACTICES

### ✅ DO's:
```
1. ✓ Selalu input batch number & expired date saat stock in
2. ✓ Terapkan FIFO (First In First Out)
3. ✓ Lakukan stock opname rutin (minimal 1x per bulan)
4. ✓ Monitor expired date secara berkala
5. ✓ Update stock adjustment segera saat ada barang rusak/hilang
6. ✓ Review low stock daily
7. ✓ Simpan produk sesuai storage temperature
8. ✓ Label semua produk dengan jelas
9. ✓ Backup data secara rutin
10. ✓ Training staff tentang workflow
```

### ❌ DON'Ts:
```
1. ✗ Jangan skip input expired date
2. ✗ Jangan terima barang tanpa cek fisik
3. ✗ Jangan complete stock in sebelum verifikasi
4. ✗ Jangan abaikan low stock alerts
5. ✗ Jangan simpan obat sembarangan
6. ✗ Jangan lupa update adjustment saat ada perubahan
7. ✗ Jangan approve PO tanpa review
8. ✗ Jangan mix batch yang berbeda
```

---

## 8️⃣ QUICK REFERENCE

### Keyboard Shortcuts (Django Admin):
```
• Ctrl/Cmd + S     → Save
• Ctrl/Cmd + K     → Search
• /                → Focus search
• Esc              → Close modal
```

### Status Colors:
```
🟢 Green   → OK, Completed, Approved, Active
🔵 Blue    → Submitted, Overstock
🟡 Yellow  → Warning, 90 days to expire
🟠 Orange  → Low Stock, 30 days to expire
🔴 Red     → Out of Stock, Expired, Cancelled
⚫ Gray    → Draft, Inactive
🟣 Purple  → Special (Opname, Narcotic)
```

### Auto-Generated Numbers:
```
PO-20241204-001     → Purchase Order
RCV-20241204-001    → Stock In Receipt
OPN-20241204-001    → Stock Opname
ADJ-20241204-001    → Stock Adjustment
BATCH-20241204-PRD001 → Batch Number
```

---

## 9️⃣ TROUBLESHOOTING

### Common Issues:

**Q: Stock tidak update setelah Stock In?**
A: Pastikan status Stock In sudah "Completed". Klik "Complete & Update Stock".

**Q: Tidak bisa approve PO?**
A: Pastikan status PO adalah "Submitted" dan user punya role Apoteker/Admin.

**Q: Batch number tidak muncul?**
A: Batch number auto-generate saat save. Atau input manual jika perlu.

**Q: Expired date error?**
A: Format: YYYY-MM-DD. Atau gunakan date picker.

**Q: Current Stock tidak akurat?**
A: Run command: `python manage.py update_all_stock`

**Q: Permission denied?**
A: Check user role & permissions. Contact admin.

---

## 🎯 SUMMARY

### Complete Flow:
```
1. Setup Master Data (Admin/Apoteker)
   ↓
2. Add Products (Admin/Apoteker)
   ↓
3. Check Stock → Create PO (Purchasing)
   ↓
4. Submit PO (Purchasing)
   ↓
5. Approve PO (Apoteker)
   ↓
6. Send to Supplier (Purchasing)
   ↓
7. Receive Goods → Stock In (Gudang)
   ↓
8. Complete Stock In (Gudang/Apoteker)
   ↓
9. Store Products (Gudang)
   ↓
10. Monitor Stock Daily (All)
    ↓
11. Stock Opname Monthly (Gudang/Apoteker)
    ↓
12. Adjustments as needed (Gudang/Apoteker)
```

### Key Success Factors:
- ✅ Accurate data entry
- ✅ Regular monitoring
- ✅ Clear communication between roles
- ✅ Follow FIFO principle
- ✅ Timely stock opname
- ✅ Proper storage management

---

**📞 Need Help?**
Contact your system administrator or refer to README.md for technical details.
