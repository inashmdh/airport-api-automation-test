# Airport Gap API Automation Test

Proyek final project: API Automation Test untuk [Airport Gap API](https://airportgap.com/docs)
menggunakan **Pytest**, **Requests**, dan **Allure Report**.

## Cakupan Test

10 endpoint beserta negative test-nya (total 29 test):

| # | Endpoint | Positif | Negatif |
|---|---|---|---|
| 1 | `GET /airports` | ✅ | path salah (404) |
| 2 | `GET /airports/:id` | ✅ | ID tidak ada (404) |
| 3 | `POST /airports/distance` | ✅ | parameter kurang, bandara tidak valid (422) |
| 4 | `POST /tokens` | ✅ | password salah, email tidak terdaftar, data kosong (401) |
| 5 | `GET /favorites` | ✅ | tanpa token (401) |
| 6 | `POST /favorites` | ✅ | duplikat, tanpa token, tanpa airport_id, airport tidak valid |
| 7 | `GET /favorites/:id` | ✅ | ID tidak ada (404), tanpa token (401) |
| 8 | `PATCH /favorites/:id` | ✅ | ID tidak ada (404), tanpa token (401) |
| 9 | `DELETE /favorites/:id` | ✅ | ID tidak ada (404), tanpa token (401) |
| 10 | `DELETE /favorites/clear_all` | ✅ | tanpa token (401) |

## Struktur Proyek

```
airport_api/
├── config/
│   └── config.py          # base URL
├── data/
│   └── data.py            # test data
├── services/
│   └── api_client.py      # API client / service layer
├── tests/                 # test per endpoint
├── conftest.py            # pytest fixtures (token, client, favorite_id)
├── requirements.txt
└── .gitignore
```

- **config/**: konfigurasi base URL.
- **data/**: test data dipisahkan dari kode test.
- **services/**: semua request ke API dikumpulkan di satu class (`AirportGapClient`).
- **conftest.py**: fixture untuk mengambil token otomatis dan menyiapkan data favorit, sehingga tiap test terisolasi.

## Cara Install

```bash
pip install -r requirements.txt
```

Sebelum menjalankan, isi email dan password akun Airport Gap di `data/data.py`
(`LOGIN_DATA["valid_user"]`). Akun bisa dibuat di https://airportgap.com.

## Cara Menjalankan

Jalankan semua test:

```bash
pytest -v
```

Jalankan satu file dengan menampilkan output:

```bash
pytest tests/test_get_airports.py -v -s
```

## Allure Report

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Hasil Test

### Allure Report - Overview
![Allure overview](screenshots/allure-overview.png)

### Allure Report - Behaviors
![Allure behaviors](screenshots/allure_behavior.png)

## Catatan

- Test `clear_all` menghapus semua favorit pada akun, jadi gunakan akun khusus latihan.
- Token tidak ditulis di kode, melainkan diambil otomatis lewat fixture di `conftest.py`.

## Author

Inas H