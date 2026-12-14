---
brand: Mercedes-Benz
model: C250
generation: C-Class
production_years: "2018-2020"
engine_codes: [M264]
transmission_codes: ["[VERIFY VIA VIN / ETK]"]
drivetrain: "[VERIFY VIA VIN / ETK]"
source: product.json
---

# Mercedes-Benz C250 (C-Class) — Parts & Fitment Knowledge Base

## Overview
This knowledge base documents spare parts, consumables, and fitment rules for the **Mercedes-Benz C250 (C-Class, 2018-2020)** in the **Indonesia / ASEAN (RHD)** market context, grounded strictly in Bengkel Maju Jaya Motor's `data/json/product.json` (last updated `2026-12-14`). Records are filtered with single-generation isolation (`generation == "C-Class"` and `model == "C250"`, plus items marked `is_universal == true`), yielding **3 model-specific part(s)** and **4 universal consumable(s)**.

## Fitment Rules & Year Bounds (`year_from` / `year_to`)
- **Applicable Engine Codes in `product.json`:** `M264`
- **Nullable Year Convention:**
  - `year_from: null` means from the start of the generation (`[VERIFY VIA VIN / ETK]` for exact month/year cutoff).
  - `year_to: null` means through the end of the generation (`[VERIFY VIA VIN / ETK]` for exact month/year cutoff).
  - Both `year_from: null` and `year_to: null` mean **all production years** of that generation/model fit unless restricted by `engine_codes` or `notes`.
- **Product-Specific Fitment Caveats in `product.json`:
  - `PRD-101` (Oil Filter Mercedes-Benz 10W-40 1L): Engines `[M264]`, Years `2018-2020` — Oil filter designed for Mercedes-Benz C-Class engines, ensuring optimal filtration and engine protection.
  - `PRD-103` (Spark Plug Mercedes-Benz): Engines `[M264]`, Years `2018-2020` — Standard spark plug for Mercedes-Benz C-Class engines.
  - `PRD-106` (Front Brake Pad Set C250 2018-2020): Engines `[M264]`, Years `2018-2020` — Front brake pad set compatible with Mercedes-Benz C250 models (2018–2020).
- **Universal Items (`is_universal: true`):** Apply across all vehicle generations/models in `product.json` (`PRD-007`, `PRD-021`, `PRD-036`, `PRD-037`).
- **Mandatory VIN / ETK Verification:** `product.json` does not store exact OEM part numbers, transmission codes, or SA option codes; always verify `[VERIFY VIA VIN / ETK]` fields using the vehicle's VIN in Mercedes XENTRY/ETK.

## Catalog Parts by System

### Engine & Filtration
| Product Code | Part Name | OEM Part Number | Brand | Fitment (Gen / Model / Engines / Years) | Location | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| PRD-101 | Oil Filter Mercedes-Benz 10W-40 1L | [VERIFY VIA VIN / ETK] | Mercedes-Benz | C-Class / C300 / M264 / 2018–2020 | Kontainer No. 05 | Oil filter designed for Mercedes-Benz C-Class engines, ensuring optimal filtration and engine protection. (Stock: 20 pcs; Price: Rp 180.000) |

### Ignition & Fuel
| Product Code | Part Name | OEM Part Number | Brand | Fitment (Gen / Model / Engines / Years) | Location | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| PRD-103 | Spark Plug Mercedes-Benz | [VERIFY VIA VIN / ETK] | Bosch | C-Class / C300 / M264 / 2018–2020 | Kontainer No. 07 | Standard spark plug for Mercedes-Benz C-Class engines. (Stock: 120 pcs; Price: Rp 7.500) |

### Braking System
| Product Code | Part Name | OEM Part Number | Brand | Fitment (Gen / Model / Engines / Years) | Location | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| PRD-106 | Front Brake Pad Set C250 2018-2020 | [VERIFY VIA VIN / ETK] | Bosch | C-Class / C250 / M264 / 2018–2020 | Kontainer No. 06 | Front brake pad set compatible with Mercedes-Benz C250 models (2018–2020). (Stock: 20 set; Price: Rp 320.000) |

### Suspension & Steering
| Product Code | Part Name | OEM Part Number | Brand | Fitment (Gen / Model / Engines / Years) | Location | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| [NONE IN product.json — VERIFY VIA VIN / ETK] | - | [VERIFY VIA VIN / ETK] | - | - | - | No matching items in product.json for this subsystem |

### Cooling System
| Product Code | Part Name | OEM Part Number | Brand | Fitment (Gen / Model / Engines / Years) | Location | Notes |
| --- | --- | --- | --- | --- | --- | --- |

### Fluids, Chemicals & Other
| Product Code | Part Name | OEM Part Number | Brand | Fitment (Gen / Model / Engines / Years) | Location | Notes |
| --- | --- | --- | --- | --- | --- | --- |
## Diagnostic & Fitment Notes
- **Misfire / Rough Idle / Ignition & Injector Maintenance:** Applicable items in `product.json` include `PRD-103` (Spark Plug Mercedes-Benz) and `PRD-021` (Pembersih Injektor & Karburator STP 500ml, `is_universal: true`). Verify spark plug type/gap and ignition coil compatibility via VIN / ETK if running rough or misfiring.
- **Brake Inspection & Fluid Flush:** Available items in `product.json`: `PRD-106` (Front Brake Pad Set C250 2018-2020; Front disc brake pads for 2018–2020 C250), `PRD-007` (Minyak Rem Prestone DOT 4 300ml, `is_universal: true`), `PRD-037` (Brake & Parts Cleaner Wurth 500ml, `is_universal: true`). Always verify rotor diameter, caliper variant, and SA options (e.g., sport / AMG suspension) via VIN / ETK before fitting front pads.
- **Cooling System & Overheating Checks:** Applicable items: `PRD-036` (Air Radiator Coolant BMW Genuine Antifreeze Blue 1.5L, `is_universal: true` — dilute 1:1 with distilled water). Verify cooling system hoses/thermostat OEM numbers via VIN / ETK if replacement hardware is needed.
- **Mandatory VIN / ETK Verification Triggers for C-Class C250:** Confirm the exact Mercedes-Benz OEM part number (`[VERIFY VIA VIN / ETK]`), transmission code (`[VERIFY VIA VIN / ETK]`), Indonesia/ASEAN RHD market trim differences, and any unstocked subsystems (`Suspension & Steering`, sensors) in XENTRY/ETK prior to ordering.

### Source `product.json` Records:
```json
[
  {
    "product_code": "PRD-007",
    "product_name": "Minyak Rem Prestone DOT 4 300ml",
    "category": "Sistem Pengereman",
    "brand": "Prestone",
    "unit": "botol",
    "qty": 22,
    "cost_price": 32000,
    "last_selling_price": 45000,
    "selling_price": 48000,
    "location": "Kontainer No. 12",
    "description": "Cairan rem hidrolik spesifikasi DOT 4 dengan titik didih tinggi untuk pengereman berat.",
    "is_universal": true,
    "fitment": []
  },
  {
    "product_code": "PRD-021",
    "product_name": "Pembersih Injektor & Karburator STP 500ml",
    "category": "Perawatan & Kimia",
    "brand": "STP",
    "unit": "kaleng",
    "qty": 16,
    "cost_price": 39000,
    "last_selling_price": 55000,
    "selling_price": 58000,
    "location": "Kontainer No. 07",
    "description": "Cairan semprot pembersih kerak karbon pada throttle body, injektor, dan ruang karburator.",
    "is_universal": true,
    "fitment": []
  },
  {
    "product_code": "PRD-036",
    "product_name": "Air Radiator Coolant BMW Genuine Antifreeze Blue 1.5L",
    "category": "Sistem Pendingin",
    "brand": "BMW Genuine",
    "unit": "botol",
    "qty": 16,
    "cost_price": 165000,
    "last_selling_price": 215000,
    "selling_price": 225000,
    "location": "Kontainer No. 07",
    "description": "Konsentrat cairan pendingin radiator resmi BMW bebas nitrit & fosfat (campur 1:1 dengan air suling).",
    "is_universal": true,
    "fitment": []
  },
  {
    "product_code": "PRD-037",
    "product_name": "Brake & Parts Cleaner Wurth 500ml",
    "category": "Perawatan & Kimia",
    "brand": "Wurth",
    "unit": "kaleng",
    "qty": 20,
    "cost_price": 55000,
    "last_selling_price": 78000,
    "selling_price": 82000,
    "location": "Kontainer No. 07",
    "description": "Cairan semprot pembersih cakram rem, kaliper, dan komponen mesin dari minyak dan debu kampas.",
    "is_universal": true,
    "fitment": []
  },
  {
    "product_code": "PRD-101",
    "product_name": "Oil Filter Mercedes-Benz 10W-40 1L",
    "category": "Filter & Asupan Udara",
    "brand": "Mercedes-Benz",
    "unit": "pcs",
    "qty": 20,
    "cost_price": 120000,
    "last_selling_price": 160000,
    "selling_price": 180000,
    "location": "Kontainer No. 05",
    "description": "Oil filter designed for Mercedes-Benz C-Class engines, ensuring optimal filtration and engine protection.",
    "is_universal": false,
    "fitment": [
      {
        "generation": "C-Class",
        "model": "C300",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Suitable for 2018–2020 C300 models with M264 engine."
      },
      {
        "generation": "C-Class",
        "model": "C200",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Suitable for 2018–2020 C200 models with M264 engine."
      },
      {
        "generation": "C-Class",
        "model": "C250",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Suitable for 2018–2020 C250 models with M264 engine."
      },
      {
        "generation": "C-Class",
        "model": "C430",
        "engine_codes": [
          "M276"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Suitable for 2018–2020 C430 (AMG C43) models with M276 V6 engine."
      }
    ]
  },
  {
    "product_code": "PRD-103",
    "product_name": "Spark Plug Mercedes-Benz",
    "category": "Pengapian",
    "brand": "Bosch",
    "unit": "pcs",
    "qty": 120,
    "cost_price": 5000,
    "last_selling_price": 7000,
    "selling_price": 7500,
    "location": "Kontainer No. 07",
    "description": "Standard spark plug for Mercedes-Benz C-Class engines.",
    "is_universal": false,
    "fitment": [
      {
        "generation": "C-Class",
        "model": "C300",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Compatible with 2018–2020 C300."
      },
      {
        "generation": "C-Class",
        "model": "C200",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Suitable for 2018–2020 C200 models with M264 engine."
      },
      {
        "generation": "C-Class",
        "model": "C250",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Suitable for 2018–2020 C250 models with M264 engine."
      }
    ]
  },
  {
    "product_code": "PRD-106",
    "product_name": "Front Brake Pad Set C250 2018-2020",
    "category": "Sistem Pengereman",
    "brand": "Bosch",
    "unit": "set",
    "qty": 20,
    "cost_price": 240000,
    "last_selling_price": 300000,
    "selling_price": 320000,
    "location": "Kontainer No. 06",
    "description": "Front brake pad set compatible with Mercedes-Benz C250 models (2018–2020).",
    "is_universal": false,
    "fitment": [
      {
        "generation": "C-Class",
        "model": "C250",
        "engine_codes": [
          "M264"
        ],
        "year_from": 2018,
        "year_to": 2020,
        "notes": "Front disc brake pads for 2018–2020 C250."
      }
    ]
  }
]
```
