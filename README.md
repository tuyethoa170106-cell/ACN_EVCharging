# Workplace EV charging load forecasting at Caltech and JPL (ACN-Data), ADY201m

Một dự án, bốn notebook, một thư mục. Mọi biểu đồ theo tông xanh dương và hồng, hiện ngay trong notebook và được lưu vào `report/`. Dự án chạy lại được cho đề cương *Workplace EV Charging Load Forecasting at Caltech and JPL from ACN-Data with Weather and Price Covariates*. Lần chạy đầu: 12/11/2026. Kiểm tra lại ngày 12 và 13/11/2026 trong các điều kiện: giải nén sạch, kernel khởi động ngoài thư mục dự án, mã hoá mặc định cp1252 như Windows. Đã chạy trên Python 3.11, 3.12, 3.13 và 3.14, kể cả một Python 3.12 không venv có pandas 3 giống máy người dùng (xem `CHANGES.md` Phần 3 đến 5). Bản v6 (14/11/2026) thêm hai phần mà tên bài hứa: nhiệt độ thật (NOAA LCD, file nhóm tải về) cùng giá điện bổ sung từ file CAISO OASIS gốc, và mô hình nền Chronos, TimesFM (Notebook_E chạy trên Colab); xem mục *Nhiệt độ và mô hình nền* bên dưới và `CHANGES.md` Phần 8.

## Bốn notebook và quan hệ giữa chúng

| Notebook | Vai trò | Đọc | Ghi vào |
|---|---|---|---|
| `Notebook_A_ACN_EVCharging.ipynb` | dữ liệu, so sánh nguồn, làm sạch, EDA, SQL, RQ1 theo đề cương | `data/raw/` | `data/processed/` (`acn.parquet`, `feat.parquet`, `manifest.json`), `report/` |
| `Notebook_B_ACN_EVCharging.ipynb` | mô hình, RQ2 và RQ3 theo đề cương | `data/processed/feat.parquet` | `report/` |
| `Notebook_C_ACN_EVCharging.ipynb` | bản chung của môn: dữ liệu, EDA, SQL | `data/raw/primary.csv`, `secondary.csv` (xuất từ `acn.parquet` của A) | `data/processed/cd/`, `report/cd/`, `sql/cd/` |
| `Notebook_D_ACN_EVCharging.ipynb` | bản chung của môn: sáu họ mô hình, năm seed, hai tầm, RQ2 và RQ3 | `data/processed/cd/feat.parquet` | `report/cd/` |
| `Notebook_E_Foundation_Models_Colab.ipynb` | mô hình nền zero-shot (Chronos-Bolt, Chronos-2, TimesFM 2.5, Chronos-T5) trên đúng các dòng kiểm thử của D; **chạy trên Google Colab** | `feat.parquet`, `manifest.json` của C (tải lên Colab) | `foundation_results.zip`, B và D tự đọc |

A và B là bản theo đề cương của đề tài; C và D là khung chung của môn điền cho đề này. Hai cặp trả lời cùng câu hỏi nghiên cứu trên cùng dữ liệu (C dùng đúng bảng site-giờ của A), nên con số mô tả trùng nhau (tải giảm 84,2% ở Caltech và 69,9% ở JPL sau 15/03/2020). Số đo mô hình khác nhau vì bộ đặc trưng khác nhau (B 12 cột, D 20 cột); `CHANGES.md` Phần 2 mục 4 giải thích và có bảng so sánh. Đầu ra của C và D nằm trong các thư mục con `cd/` vì A/B đã dùng cùng tên file (20 file trùng tên, trong đó `feat.parquet` và `manifest.json`; D kiểm tra MD5 của bảng đặc trưng nên chạy chung thư mục sẽ báo lỗi).

## Chạy lại nhanh nhất: một lệnh

Trong VS Code mở thư mục `ACN_EVCharging_v6`, mở *Terminal > New Terminal* rồi gõ lệnh với đúng Python bạn dùng làm kernel (Python bản Microsoft Store: `py -3.12`):

```powershell
py -3.12 run_all.py
```

`run_all.py` chạy lần lượt A, B, `export_cd_inputs.py`, C, D, `diag_feature_sets.py`, `audit_data.py`, rồi tạo `report/gallery.html`. Bước 2 của A dựng bảng nhiệt độ từ các file NOAA LCD có sẵn trong gói (vài giây, không cần mạng). Cả quá trình mất khoảng 70 phút trên máy 2 nhân; D chiếm phần lớn thời gian. Màn hình in ô đang chạy. Mỗi notebook được lưu lại kèm kết quả và mọi biểu đồ ngay trong notebook, nên mở ra là thấy. Muốn chạy một phần: `py -3.12 run_all.py C D`.

Nếu một bước lỗi, `run_all.py` dừng ở đó và ghi tên ô cùng thông báo lỗi vào `report/run_log.txt`. Gửi file đó là đủ để tìm ra lỗi.

**Xem tất cả biểu đồ một lần:** mở `report/gallery.html` bằng trình duyệt. Trang này có 47 hình, theo tông xanh dương và hồng (thêm 3 hình mô hình nền sau khi có kết quả Notebook_E).

## Nhiệt độ và mô hình nền (bản v6)

**Nhiệt độ (Weather Covariates).** Nguồn là bốn file NOAA Local Climatological Data (LCD v2) của trạm USW00023152, sân bay Burbank-Glendale-Pasadena, cách Caltech 22,5 km và cách JPL 17 km, năm 2018 đến 2021. Nhóm đã tải các file này từ NCEI và để trong thư mục Drive "pasadena"; gói đặt chúng ở `data/raw/weather_raw/`. Bước 2 của Notebook_A gọi `src/fetch_covariates.py` khi chưa có `data/raw/pasadena_hourly.csv`. Script lấy nhiệt độ khô của bản tin METAR định kỳ (khoảng HH:53) cho giờ HH. Ngày trong LCD là giờ đồng hồ địa phương; script tự kiểm tra điều này qua ngày đổi giờ mùa xuân, ngày duy nhất không có bản tin 02:53. Khoảng trống không quá 3 giờ được nội suy, khoảng dài hơn để trống. Kết quả: 30.696 giờ, đủ 100%, từ 1,7 đến 45,6 °C (45,6 °C là đợt nóng kỷ lục ngày 06/09/2020). Nếu thiếu file LCD, script tự tải từ NCEI, rồi thử ISD-Lite, rồi Open-Meteo. MD5 của mọi file đầu vào được ghi trong `data/raw/weather_source.json`, và `audit_data.py` kiểm tra lại các MD5 này. Sau đó A tự xuất lại `primary.csv`, `secondary.csv`, nên C và D có cột `temp` (C, D: `EXOG_COLS = ["price", "temp"]`; D thêm hai dòng ablation "without temperature", "without price").

**Giá điện (Price Covariates).** Giá chính vẫn là bản mirror GitHub của OASIS (01/05/2018 đến 30/03/2021). Thư mục Drive "caiso" của nhóm có file OASIS gốc theo ngày (báo cáo PRC_LMP, thị trường DAM, mọi nút). `src/build_caiso_from_oasis.py` lấy nút TH_SP15_GEN-APND từ 143 file và ghi `data/raw/caiso_oasis_sp15_hourly.csv`, kèm MD5 từng file zip trong `caiso_oasis_manifest.json`. 143 ngày này gồm ngày cuối và ngày đầu mỗi tháng (mirror thiếu hoặc thiếu một giờ), 25 đến 30/04/2018, 31/03 đến 03/06/2021 và các ngày đổi giờ. So với file gốc, phát hiện một lỗi của chính dự án: script dựng file giá từ mirror đếm giờ từ nửa đêm theo UTC, nên ở 7 ngày đổi giờ mọi giờ sau lúc đổi giờ bị lệch một giờ (135 giờ, 0,6% chuỗi giá). Lỗi đã được sửa trong `src/build_raw_from_mirrors.py` và `caiso_price_hourly.csv` đã được dựng lại. Sau khi sửa, trên 926 giờ (40 ngày, kể cả ngày đổi giờ) mà cả hai nguồn cùng có, giá trùng nhau tuyệt đối. Notebook_A dùng OASIS cho mọi ngày OASIS có, còn lại dùng mirror. Chưa lấy được giai đoạn 04/06 đến 14/09/2021 (trừ 08, 13 và 15/06) và 15 file lớn hơn 10 MB (6 ngày năm 2020, 9 ngày năm 2021), vì công cụ đọc Google Drive giới hạn kích thước và tổng dung lượng tải. Cách bổ sung có trong mục *Việc còn thiếu*.

**Mô hình nền (Generative Foundation Models).** Cần trọng số từ Hugging Face và GPU, nên chạy trên Google Colab:

1. Chạy dự án trên máy bạn một lần (`py -3.12 run_all.py`), để `data/processed/cd/feat.parquet` có cột nhiệt độ.
2. Mở https://colab.research.google.com, *File > Upload notebook*, chọn `Notebook_E_Foundation_Models_Colab.ipynb`. *Runtime > Change runtime type > T4 GPU*, rồi *Runtime > Run all*.
3. Khi ô đầu hỏi file, chọn cùng lúc `data/processed/cd/feat.parquet` và `data/processed/cd/manifest.json`.
4. Ô cuối tải về `foundation_results.zip`. Chép file này vào thư mục dự án (cạnh `run_all.py`), không cần giải nén, rồi chạy `py -3.12 run_all.py B D audit gallery`.

Notebook_E dự báo **mọi** dòng kiểm thử của D (khoảng 30.000 gốc dự báo, hai tầm 1 và 24 giờ). Ở mỗi gốc t, mô hình chỉ thấy 512 giờ trước t và không được huấn luyện trên dữ liệu ACN. B (Bước 6b) và D (Step 6a-3, RQ3-7) tự giải nén, đối chiếu từng giá trị thật với bảng của mình rồi mới chấm điểm, và ghi các file sau: `report/table_rq3_foundation.csv` (so với LightGBM cố định và LightGBM huấn luyện lại hằng tháng), `report/cd/table_rq2_foundation.csv` (trước và sau 15/03/2020, kiểm định Wilcoxon), `report/cd/table_rq3_foundation_intervals.csv` (độ phủ, độ rộng, interval score, CRPS, so với conformal), cùng các hình `fig_rq3_foundation.png`, `fig_rq2_foundation_regime.png`, `fig_rq3_generative.png`. Chưa có zip thì các ô này in "not run yet" và chạy tiếp.

## Nếu VS Code báo "kernel is dead" hoặc "The kernel crashed"

Kernel chết ở một ô nặng (thường là ô 6a-2 của Notebook_D) mà không có dòng lỗi đỏ. Trên Windows, nguyên nhân hay gặp là quá nhiều luồng native chạy cùng lúc hoặc thiếu RAM. Bản này đã có sẵn ba biện pháp:

1. Ô 0 giới hạn số luồng của OpenBLAS và OpenMP trước khi nạp thư viện, và in ra RAM còn trống. Nếu còn dưới 2,5 GiB, ô sẽ cảnh báo. D cần khoảng 2 GiB.
2. Ô 6a-2 lưu tiến độ sau mỗi lần huấn luyện vào `report/cd/checkpoint_6a2.pkl`. Chạy lại sẽ tiếp tục từ chỗ đã dừng, với cùng kết quả.
3. `run_all.py` ghi rõ "kernel stopped" vào `report/run_log.txt` nếu kernel chết.

Nếu vẫn bị: bấm **Show Jupyter Logs** trong hộp thoại lỗi rồi gửi 20 dòng cuối, kèm `report/run_log.txt`. Sau đó đóng trình duyệt, bấm **Restart Kernel** và chạy lại notebook từ Ô 0 (hoặc chạy `py -3.12 run_all.py D`).

## Chạy lại (Windows, macOS, Linux)

1. **Giải nén toàn bộ zip vào một chỗ mới.** Thư mục dự án tên là `ACN_EVCharging_v6`, nên không đè lên các bản cũ (`ACN_EVCharging`, `ACN_EVCharging_v4`, `ACN_EVCharging_v5`). Nên xoá các bản cũ để khỏi mở nhầm. Không mở notebook tải lẻ ra ngoài thư mục.
2. Trong VS Code chọn *File > Open Folder* và mở thư mục `ACN_EVCharging_v6` (thư mục có `data/`, `report/` và bốn notebook).
3. Mở `Notebook_A_ACN_EVCharging.ipynb`, chọn kernel là một Python 64-bit 3.11 trở lên. Python đang có trên máy cũng được, kể cả bản Microsoft Store.
4. Bấm *Run All*. **Ô 0** chạy đầu tiên và làm hai việc. Thứ nhất, nó tự tìm thư mục dự án, kể cả khi VS Code khởi động kernel ở `Downloads`. Thứ hai, nó tự cài bằng pip các thư viện còn thiếu hoặc cũ hơn bản đã chạy thử, không hạ phiên bản thư viện nào, rồi chạy tiếp. Lần đầu có thể mất vài phút để cài.
5. Lần lượt chạy B, rồi C, rồi D theo bảng dưới.

Bốn notebook đã chạy trọn với hai bộ thư viện (xem `CHANGES.md` Phần 5). Bộ thứ nhất là bộ ghim trong `requirements.txt`, cho ra các số trong `report/`. Bộ thứ hai là Python 3.12 không venv với pandas 3.0.5, numpy 2.5.3, pyarrow 25.0.1, DuckDB 1.5.6, scipy 1.18.1, matplotlib 3.11.2, giống máy người dùng. Kết quả của hai bộ trùng nhau.

**Môi trường kiểm chứng (không bắt buộc).** Nếu muốn có đúng phiên bản thư viện của bản kiểm chứng, hoặc không muốn cài thêm gói vào Python chung của máy, hãy tạo venv riêng trong thư mục dự án (Python 3.11 đến 3.14, khuyên dùng 3.12) rồi chọn interpreter `.venv`:

```powershell
# Windows (PowerShell), đứng trong thư mục ACN_EVCharging_v6
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1        # nếu bị chặn: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install -r requirements.txt
```

```bash
# macOS / Linux
python3.12 -m venv .venv && source .venv/bin/activate && python -m pip install -r requirements.txt
```

Không chạy `pip freeze > requirements.txt`, vì lệnh này ghi đè danh sách đã ghim. Đặt `AUTO_INSTALL = False` ở dòng đầu Ô 0 nếu không muốn ô tự cài; khi đó ô chỉ in lệnh cài.

Thứ tự chạy (thời gian đo trên máy 2 nhân):

| Bước | Lệnh | Thời gian |
|---|---|---|
| 1 | `Notebook_A_ACN_EVCharging.ipynb` | khoảng 20 giây |
| 2 | `Notebook_B_ACN_EVCharging.ipynb` | khoảng 12 phút |
| 3 | `python src/export_cd_inputs.py` (xuất `primary.csv`, `secondary.csv` cho C; đã có sẵn trong gói) | vài giây |
| 4 | `Notebook_C_ACN_EVCharging.ipynb` | khoảng 20 giây |
| 5 | `Notebook_D_ACN_EVCharging.ipynb` (Random Forest tốn thời gian nhất) | khoảng 50 phút |
| 6 | `python src/diag_feature_sets.py` (bảng so bộ đặc trưng của B và D) | khoảng 4 phút |
| 7 | `python src/audit_data.py` (kiểm tra dữ liệu, ghi `report/data_audit.md`) | dưới 1 phút |

B chỉ cần A; D chỉ cần C; C đọc bảng site-giờ của A. Các script trong `src/` chạy được từ bất kỳ thư mục nào. Gói zip đã có sẵn mọi kết quả, nên muốn xem kết quả thì không cần chạy lại.

## Dữ liệu có thật và sạch không: cách tự kiểm tra

- `python src/audit_data.py` so MD5 của 12 file dữ liệu gốc trong `data/raw/` (6 file của bản đầu, 4 file nhiệt độ LCD, 2 file giá OASIS) với `data/checksums.json` (phát hiện file hỏng hoặc bị sửa sau khi giải nén) và chạy lại mọi kiểm tra trong `report/data_audit.md`; file do notebook tạo được kiểm tra theo nội dung: mã phiên không trùng, thời gian hợp lệ, công suất không vượt bộ sạc, đối chiếu API với bản static, lưới giờ đủ, bảo toàn năng lượng từ phiên sang giờ, không có dòng code nào sinh dữ liệu ngẫu nhiên.
- `data/raw/data_sources.json` ghi repository, commit và MD5 của 66 file nguồn. Ngày 12/11/2026 đã tải lại các repository từ GitHub: commit hiện tại trùng commit đã ghi, 66/66 file khớp MD5, và dựng lại bằng `src/build_raw_from_mirrors.py`, `src/build_from_static.py` cho ra `acn_api_sessions.parquet`, `acn_sessions_static.parquet`, `acn_session_hours.parquet`, `caiso_price_hourly.csv` giống hệt bản trong gói.
- **Không trùng lặp** (mục 4b của `report/data_audit.md`):
  - Hai mirror có tổng 103.841 bản ghi, gồm 65.062 phiên duy nhất và 38.779 bản ghi có ở cả hai mirror; mỗi bản ghi chỉ giữ một lần theo `api_id`.
  - Mỗi phiên bù từ bản static (311 phiên ở Caltech, 1.937 ở JPL) đều không có API nào cùng trạm với giờ cắm lệch dưới 10 phút.
  - Trong 67.310 phiên chỉ có 1 phiên chồng thời gian lên phiên trước ở cùng trạm; phiên này có sẵn trong dữ liệu API, không do ghép nguồn.
  - Bảng site-giờ không trùng (site, giờ).
  - Đầu ra của A/B (`report/`, `data/processed/`) và của C/D (`report/cd/`, `data/processed/cd/`) nằm ở hai thư mục riêng, không ghi đè nhau.

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `run_all.py` | Chạy lại cả dự án bằng một lệnh (`py -3.12 run_all.py`); nhật ký ở `report/run_log.txt` |
| `report/gallery.html` | Mọi biểu đồ (A, B, C, D) trên một trang, mở bằng trình duyệt |
| `CHANGES.md` | Mọi chỗ khác bản mẫu của giảng viên (Phần 1: A/B; Phần 2: C/D), lỗi của bản mẫu, đính chính và hạn chế |
| `data/raw/acn_api_sessions.parquet` | 65.062 phiên sạc, đúng các trường của ACN-Data API (UTC) |
| `data/raw/acn_sessions_static.parquet`, `acn_session_hours.parquet` | Bảng phiên và bảng phiên-giờ dựng từ 85.870 file chuỗi thời gian của ACN-Data-Static |
| `data/raw/caiso_price_hourly.csv` | Giá day-ahead SP15 theo giờ (mirror GitHub), 01/05/2018 đến 30/03/2021 |
| `data/raw/caiso_oasis_sp15_hourly.csv`, `caiso_oasis_manifest.json` | Giá SP15 từ 143 file OASIS gốc (thư mục Drive "caiso"), MD5 từng file |
| `data/raw/weather_raw/LCD_USW00023152_2018.csv` đến `_2021.csv` | Quan trắc NOAA LCD của trạm Burbank (thư mục Drive "pasadena") |
| `data/raw/primary.csv`, `secondary.csv` | Đầu vào của C: tải theo site-giờ và giá (xuất bằng `src/export_cd_inputs.py`); `primary_snapshot.csv` là bản chuẩn hoá do C ghi lại |
| `data/raw/data_sources.json` | Nguồn gốc: kho GitHub, commit, file, số dòng, md5 |
| `data/processed/` | `acn.parquet` (bảng site-giờ), `feat.parquet` và `manifest.json` (bàn giao A sang B) |
| `data/processed/cd/` | `clean.*`, `feat.*`, `manifest.json` của C (bàn giao C sang D) |
| `report/` | Bảng, hình, `profile.html`, `params_*.json` của A/B |
| `report/cd/` | Bảng, hình, `eda_notes.md`, `exercises_C.md`, `exercises_D.md`, `ai_audit_log.csv`, `table_feature_set_attribution.csv` của C/D (`best_model.pkl`, 105 MB, được tạo khi chạy D và không nằm trong gói zip) |
| `sql/queries.sql`, `sql/cd/` | Truy vấn DuckDB của A và của C |
| `src/build_raw_from_mirrors.py` | Dựng `acn_api_sessions.parquet` và file giá từ các kho GitHub |
| `src/build_from_static.py` | Dựng hai bảng static từ kho ACN-Data-Static (4,5 GB) |
| `src/fetch_covariates.py` | Dựng nhiệt độ theo giờ từ các file LCD (thiếu file thì tải NCEI LCD, rồi ISD-Lite, rồi Open-Meteo); A tự gọi ở Bước 2. Ghi `data/raw/pasadena_hourly.csv`, `data/raw/weather_source.json` |
| `src/build_caiso_from_oasis.py` | Lấy giá SP15 từ file OASIS gốc (`*_DAM_LMP_GRP_N_N_v12_csv.zip`) và nối thêm vào `caiso_oasis_sp15_hourly.csv` |
| `Notebook_E_Foundation_Models_Colab.ipynb` | Mô hình nền trên Colab; kết quả `foundation_results.zip`, giải nén vào `data/processed/cd/foundation/` |
| `src/export_cd_inputs.py`, `src/diag_feature_sets.py` | Xuất đầu vào của C; so các bộ đặc trưng (sau D) |
| `src/audit_data.py`, `data/checksums.json`, `report/data_audit.md` | Kiểm tra dữ liệu: MD5 từng file, các kiểm tra hợp lệ, kết quả lần kiểm tra |

## Nguồn dữ liệu

| Dữ liệu | Nguồn dùng trong lần chạy này | Ghi chú |
|---|---|---|
| Phiên sạc ACN-Data, site `caltech` và `jpl` | Bản xuất API trong `yvenn-amara/ev-load-open-data` (đến 13/04/2021) và `JamalEddineEb/EV-station-forecasting` (01/2019 đến 14/09/2021) | 38.779 bản ghi có ở cả hai kho, năng lượng và thời gian trùng khớp 100%. Hợp lại: 31.424 phiên Caltech, 33.638 phiên JPL |
| Chuỗi thời gian từng phiên | `tongxin-li/ACN-Data-Static` (05/2018 đến 02/12/2020) | Dùng để kiểm tra năng lượng của API, kiểm tra cách trải kWh theo giờ, và bù khoảng API mất dữ liệu 04/08 đến 18/11/2020 |
| Giá CAISO SP15 day-ahead | `kaushikdeb/caiso-electricity-price-public-dataset` (mirror), cộng 143 file CAISO OASIS gốc trong thư mục Drive "caiso" của nhóm | Mirror thiếu ngày cuối mỗi tháng và dừng ở 30/03/2021; các ngày đó lấy từ OASIS. Trên 926 giờ cả hai nguồn cùng có, mọi giờ trùng nhau (sau khi sửa lỗi đổi giờ của script dựng mirror). Đối chiếu thêm với một bản trích OASIS độc lập (nút SP26SLAK, 02/2019 đến 05/2020): lệch trung vị 0,52 USD/MWh, Spearman 0,97 |
| Nhiệt độ Pasadena | NOAA NCEI Local Climatological Data v2, trạm USW00023152 (Burbank-Glendale-Pasadena), file nhóm tải về và để trong thư mục Drive "pasadena" | Dữ liệu công khai của chính phủ Mỹ. Đủ 100% số giờ từ 04/2018 đến 09/2021 |

ACN-Data: Lee, Li và Low (2019), e-Energy. Kho ACN-Data-Static không có file giấy phép; trích dẫn bài gốc và xem điều khoản tại ev.caltech.edu/dataset trước khi phân phối lại dữ liệu.

## Việc còn thiếu trước khi dùng số liệu cho bài báo

1. **Nhiệt độ**: đã có (NOAA LCD). Nếu muốn so một trạm gần Caltech hơn, đặt file LCD của trạm đó vào `data/raw/weather_raw/` và sửa `LCD_ID` trong `src/fetch_covariates.py`.
2. **Giá 04/06 đến 14/09/2021**: mở Colab, *Mount Drive*, rồi chạy `!python build_caiso_from_oasis.py "/content/drive/MyDrive/<đường dẫn tới thư mục caiso>"` với file `src/build_caiso_from_oasis.py` của gói. Tải `caiso_oasis_sp15_hourly.csv` và `caiso_oasis_manifest.json` về, chép vào `data/raw/` rồi chạy lại `py -3.12 run_all.py`. Script cũng chạy được trên máy bạn nếu đã tải thư mục về.
3. **Mô hình nền**: chạy `Notebook_E_Foundation_Models_Colab.ipynb` trên Colab theo mục *Nhiệt độ và mô hình nền*. Sundial chưa có trong Notebook_E. LTSF-Linear trong D chỉ là Ridge trên các lag, đúng như bản mẫu.
4. Muốn dùng đúng API như đề cương: đặt `SOURCE = 'api'` và token ở Bước 1b của Notebook_A (nhánh này chưa chạy thử trong lần chạy đầu).
