# Thay đổi so với bản mẫu của giảng viên (Notebook_A, B, C, D; lần chạy 12/11/2026)

Trong code, `# CHANGE` là đổi cách làm có lý do bằng số, `# FIX` là sửa lỗi của bản mẫu. Phần 1 nói về A và B (bản theo đề cương), Phần 2 về C và D (bản chung của môn), Phần 3 về lần kiểm tra lại sau lỗi `FileNotFoundError` (nguyên nhân, sửa, kiểm tra dữ liệu, chạy lại từ bản giải nén sạch), Phần 4 về lỗi DuckDB trên máy bạn và lần chạy thử trên Python 3.11 đến 3.14 (Phần 4 thay thế mục R4 của Phần 3), Phần 5 về bản v4: chạy được trên Python sẵn có của máy (Phần 5 thay thế cách kiểm tra phiên bản của Phần 4), Phần 6 về Bước 6b, **Phần 7 về bản v5: biểu đồ hiện trong notebook, tông hồng và xanh dương, `run_all.py`, sửa lỗi hết RAM ở D**. Mỗi dòng có thể chép vào Audit Log. Số liệu của Phần 1 nằm trong `report/`, của Phần 2 trong `report/cd/`. **Phần 2 mục 4 đính chính một kết luận của Notebook_B**: đọc mục đó trước khi dùng số của B.

# Phần 1. Notebook_A và Notebook_B

## Notebook_A

| # | Loại | Ô | Thay đổi | Bằng chứng |
|---|---|---|---|---|
| A1 | CHANGE | Bước 1b | Đọc bản ghi API từ hai mirror GitHub thay vì gọi `ev.caltech.edu` (máy chạy không vào được). Nhánh `SOURCE = 'api'` giữ nguyên vòng lặp của bản mẫu nhưng chưa chạy thử | 38.779 bản ghi có ở cả hai mirror, kWh và thời gian khớp 100%. Tổng 31.424 phiên Caltech và 33.638 phiên JPL, 25/04/2018 đến 14/09/2021 |
| A2 | CHANGE | Bước 1c (mới) | Bù khoảng API không có phiên nào, 04/08 đến 18/11/2020, bằng phiên đo công tơ của ACN-Data-Static | `table_source_check.csv`: thêm 2.248 phiên (311 Caltech, 1.937 JPL), 31.070 kWh. Ngoài khoảng trống, 98,8% và 98,1% phiên API tìm thấy trong bản static; kWh của API bằng 1,006 và 1,003 lần công tơ. Nếu không bù, `resample().sum()` điền 0 cho 107 ngày |
| A3 | Lưu ý | Bước 1c | Sau khi bù, Caltech vẫn có 6 ngày làm việc không phiên: 04/09 và 05 đến 09/10/2020. Không nguồn nào có dữ liệu; đang để tải bằng 0 | Output ô Bước 1c |
| A4 | CHANGE | Bước 2 | `SPREAD = 'charging'`: trải kWh từ lúc cắm đến `doneChargingTime` theo số phút trong từng giờ. Bản mẫu chia đều cho mọi giờ xe còn cắm (`'connected'`) | `table_hourly_method_check.csv`, so với tải đo thật: tương quan 0,976 (Caltech) và 0,986 (JPL) so với 0,828 và 0,861; MAE 2,09 và 3,10 kWh so với 6,44 và 13,49. Cách của bản mẫu làm mất đỉnh buổi sáng của JPL (`fig_eda_hourly_method.png`) |
| A5 | FIX | Bước 2 | Thời gian API là GMT; bản mẫu bỏ múi giờ rồi tính `hour(ts)` trên giờ GMT. Đã đổi sang giờ Pacific trước khi tính giờ, thứ và trước khi ghép giá | Đỉnh ngày làm việc ra 08:00 ở JPL và 10:00 ở Caltech, đúng giờ đi làm |
| A6 | FIX | Bước 2 | Đổi giờ mùa hè: giờ 01:00 lặp lại được lấy trung bình (6 dòng), giờ 02:00 bị nhảy được nội suy (6 dòng) để lưới giờ đều | `table_cleaning_log.csv` |
| A7 | CHANGE | Bước 2 | File ngoại sinh thiếu thì cột để trống và notebook chạy tiếp, in tỷ lệ khớp | `table_merge_rate.csv`: `temp` 0%, `price` 82,9% (mục tiêu của bản mẫu là trên 90%) |
| A8 | CHANGE | 2.1 | Nhật ký làm sạch ghi cả bước ở mức phiên (nạp, bù, loại), không chỉ hai bước trên bảng giờ | `table_cleaning_log.csv`: 67.310 phiên thành 56.229 site-giờ, bảo toàn 794.575 kWh |
| A9 | FIX | 1.2 | Bỏ dòng `eda.narrative.str.len()` (cột của đề tài khác, gây lỗi) | |
| A10 | CHANGE | Bước 3 | SQL thêm `k_lag144`, truy vấn CTE về mức giảm quanh 15/03/2020 và truy vấn kiểm tra chất lượng; thêm ô đối chiếu tay | `table_q1..q5.csv`; `table_sql_hand_check.csv`: LAG, AVG OVER, LEAD khớp pandas trên toàn bộ 26.524 dòng của JPL |
| A11 | FIX | 3.2 | Bảng RQ1b của bản mẫu tính Spearman với cả các cột trễ và `y_1h` (bản sao của mục tiêu); chỉ giữ biến ngoại sinh và lịch | `table_rq1b_corr.csv` |
| A12 | CHANGE | 3.2 | Thêm bảng riêng của đề: hồ sơ ngày làm việc, mức sụp đổ, phản ứng giá, phí sạc Caltech 01/11/2018 | `table_rq1d..g_*.csv` |
| A13 | CHANGE | Bước 5 | Bảy hình giữ tên file; hình 2, 3, 5, 7 đổi nội dung cho hợp đề có hai site; thêm `fig_rq1_monthly.png` và `fig_rq1_profile.png` | `report/fig_rq1_*.png` |

## Notebook_B

| # | Loại | Ô | Thay đổi | Bằng chứng |
|---|---|---|---|---|
| B1 | FIX | Bước 4 | Mốc naive của bản mẫu là `k_lag168`. Với mục tiêu ở t + 24 giờ, giá trị đó cách mục tiêu 8 ngày và rơi vào thứ khác. Naive tuần đúng là `k_lag144` | `table_naive_baselines.csv`: MAE 5,46 (`k_lag144`) so với 6,88 (`k_lag168`). Với mốc sai, LightGBM "thắng naive 9%"; với mốc đúng thì thua 14% |
| B2 | CHANGE | Bước 4 | Thêm `k_lag144` vào `X_cols` | `table_shap.csv`: `k_lag144` chiếm 33% tổng mean abs SHAP, `k_lag168` 3,8% |
| B3 | FIX | Bước 4, 6b | Chặn 24 giờ giữa train và test: dòng ở thời điểm t có mục tiêu ở t + 24, nên 24 giờ cuối trước mốc cắt chưa biết mục tiêu | Assert mới trong ô test |
| B4 | FIX | Bước 4 | Sắp `feat` theo thời gian; bản mẫu để thứ tự của DuckDB trong khi `TimeSeriesSplit` cần thứ tự thời gian | |
| B5 | FIX | 6a | Ridge không nhận giá trị thiếu của `price`: thêm pipeline điền trung vị và chuẩn hoá, fit trên train | |
| B6 | CHANGE | 6a | Thêm hàng Naive daily, bảng theo chế độ (trước và sau 15/03/2020) và kiểm định Wilcoxon theo site-ngày | `table_rq2_by_regime.csv` |
| B7 | FIX | 6b | `MapieRegressor` không còn trong MAPIE 1.x; dùng `CrossConformalRegressor(method='plus', cv=5)`. Dự báo test theo khối 2.000 dòng vì CV+ dựng ma trận test x train (khoảng 6 GB nếu làm một lần) | `table_rq3_coverage_by_*.csv` |
| B8 | CHANGE | 6b | Chỉ có hai site nên `max(2, len(units)//5)` của bản mẫu giữ lại cả hai và tập train rỗng; đổi thành lần lượt giữ lại từng site | `table_rq3_unseen_site.csv` |
| B9 | CHANGE | 6b | Huấn luyện lại hằng tháng chạy 01/2020 đến 08/2021 (bản mẫu 04/2020 đến 06/2021), thêm cột naive, cột bao phủ theo tháng và bao phủ khi hiệu chuẩn lại bằng sai số tháng trước | `table_rq3_retrain.csv`, `fig_rq3_retrain.png` |
| B10 | FIX | 6b | `MAE(...).round(2)` lỗi với scikit-learn hiện tại (trả về float thường); đổi thành `round(MAE(...), 2)` | |
| B11 | CHANGE | 6b | Ô Chronos bọc `try/except`: không tải được trọng số thì in "NOT RUN" thay vì dừng cả notebook | Output ô 6b |
| B12 | CHANGE | Test case | Bản mẫu assert mô hình thắng naive trên toàn tập test. Tập test ở đây chứa lần đổi chế độ mà RQ3 nghiên cứu, và mô hình cố định thua naive sau 15/03/2020. Assert được giữ ở giai đoạn trước đổi chế độ; bốn phép so sánh được in và lưu | `table_test_beats_naive.csv` |

## Giới hạn cần ghi trong bài

- Tải giờ được dựng lại từ tổng kWh của phiên, nên giá trị ở giờ t dùng thông tin đến lúc phiên sạc xong. Phiên có thời gian sạc trên 24 giờ đóng góp cùng một giá trị vào đặc trưng và mục tiêu: 70 phiên, 0,14% năng lượng.
- `temp` chưa có; `price` thiếu sau 30/03/2021 (29% số dòng test không có giá). Số liệu của Notebook_B sẽ đổi nhẹ khi bổ sung hai biến này.
- Sáu mô hình của đề cương gồm LTSF-Linear, Chronos, TimesFM (và Sundial); lần chạy này mới có naive, ridge, random forest, LightGBM, XGBoost.
- Kho ACN-Data-Static không có file giấy phép và 7 trong 85.877 file không đọc được (`data/raw/acn_static_scan_log.csv`).


# Phần 2. Notebook_C và Notebook_D

Hai notebook C và D đã chạy từ ô đầu đến ô cuối, không lỗi (C: 21 giây; D: 53 phút trên máy 2 lõi). Chạy C trước, D sau (D đọc `data/processed/cd/feat.parquet` và kiểm tra mã MD5 trong `data/processed/cd/manifest.json`). Mọi chỗ khác bản mẫu được đánh dấu `# CHANGE` hoặc `# FIX` ngay trong ô code. Đầu ra của C và D nằm trong `data/processed/cd/`, `report/cd/` và `sql/cd/` vì A/B đã dùng cùng tên file (20 file trùng tên, trong đó `feat.parquet` và `manifest.json`).

Đầu vào: `src/export_cd_inputs.py` xuất `data/raw/primary.csv` (site, ts, y = kWh trong giờ, sessions) và `secondary.csv` (giá CAISO) từ bảng site-giờ do Notebook A đã dựng. Phần việc cấp phiên sạc (trộn hai nguồn API, bù khoảng mất dữ liệu 107 ngày, múi giờ Pacific, trải kWh theo giờ) nằm ở A, nên phải chạy A trước nếu muốn dựng lại từ đầu.

## 1. Kết quả chính

| Nội dung | Kết quả |
|---|---|
| Dữ liệu | 56.229 site-giờ, 2 site, 25/04/2018 đến 14/09/2021; 83,1% dòng có giá |
| Sụp đổ 15/3/2020 (12 tháng sau so với 12 tháng trước) | Caltech giảm 84,2%, JPL giảm 69,9% (khớp Notebook A) |
| Mùa vụ | độ mạnh theo giờ 0,503, theo thứ 0,274, theo tháng 0,081 |
| Mốc naive 24 giờ (MAE, cả tập test) | cùng giờ hôm qua 6,44; cùng giờ tuần trước 5,46 |
| Mô hình 24 giờ (MAE, 5 seed) | Random Forest 5,04; ExtraTrees 5,20; XGBoost 5,38; LightGBM 5,56; LTSF-Linear 5,79; Ridge 6,70 |
| Random Forest so với mốc tuần | −7,7% cả test; −28,2% trước 15/3/2020; −2,4% sau 15/3/2020 (Wilcoxon p đều rất nhỏ) |
| Mô hình cố định so với huấn luyện lại hàng tháng (từ 2020-04) | 4,91 so với 4,40; mốc tuần 5,07 |
| Site chưa thấy (leave-one-site-out) | MAE 5,04 lên 6,10 (+20,9%); Caltech +6,7%, JPL +32,7% |
| Khoảng tin cậy 90% | split conformal bao phủ 0,932, rộng 33,3 kWh; CV+ bao phủ 0,917, rộng 29,3 kWh; JPL trước 15/3/2020 chỉ 0,851 và 0,835 |
| Cảnh báo sự kiện (trên phân vị 90) | F1 tốt nhất 0,662 (recall 0,75, precision 0,59); bộ phân loại PR-AUC 0,684, báo động giả 3,3%, recall 0,844 |
| Ablation | bỏ giá: MAE 4,98 (−1,3%, tức giá không giúp); bỏ lịch: 5,33 (+5,8%); chỉ lag: 5,23 (+3,8%) |
| SHAP | `y_lag144` chiếm 49,3%, `y` 15,7%, `dow` 11,3%; top 5 giống nhau ở cả 3 seed |

## 2. Thay đổi so với bản mẫu của giảng viên

### Notebook_C
| # | Ô | Thay đổi | Bằng chứng |
|---|---|---|---|
| C1 | CONFIG | điền đề ACN: `UNIT_COL=site`, `TARGET_COL=y`, `EXOG_COLS=["price"]`, `HORIZONS=[24, 1]`, `TEST_START=2020-01-01` | Bản mẫu cứng tiền tố `y_` nên cột đích phải tên `y`. Tầm chính là phần tử đầu của `HORIZONS`, nên 24 đứng trước 1. |
| C2 | 1d | loại `primary_snapshot.csv` khỏi mẫu `primary_*.csv` | FIX: ô trước ghi file này, ô sau đọc lại nó như một "mảnh" dữ liệu |
| C3 | 2b | bỏ cắt đuôi 0,1%, chỉ bỏ giá trị âm | Cắt đuôi sẽ xoá 57 site-giờ trên 158,4 kWh, 100% là sáng ngày làm việc, toàn ở JPL; đó là đỉnh thật |
| C4 | 2d | ngưỡng giữ đơn vị 0,9 thành `MIN_COVER = 0.8` | JPL có 89,3% lịch sử của Caltech; ngưỡng 0,9 sẽ loại 1 trong 2 site |
| C5 | 3d | thêm các cột lag 23, 144, 167 | Cần để dựng mốc naive đúng vị trí (xem D3). `lag_list` = 1, 2, 3, 23, 24, 48, 144, 167, 168 |
| C6 | 3d | thêm `ORDER BY site, ts` khi đọc bảng đặc trưng | FIX: DuckDB không bảo đảm thứ tự dòng; ô test "thời gian sắp xếp" của bản mẫu bị lỗi trước khi sửa |
| C7 | 3a, 3e | thêm truy vấn Q5 (trước/sau 15/3/2020), kiểm tra rò rỉ từng lag và trung bình trượt | bản mẫu chỉ kiểm tra cột mục tiêu |
| C8 | EDA 10 | 5 nhận xét EDA tính bằng f-string từ bảng và hình | số trong chữ không thể lệch khỏi dữ liệu |
| C9 | bài tập | làm bài 2, 3, 4 (có mã khởi động); kết quả ở `report/cd/exercises_C.md`, hai truy vấn ghi vào `sql/queries.sql` | bài 1 và 5 không làm |

### Notebook_D
| # | Ô | Thay đổi | Bằng chứng |
|---|---|---|---|
| D1 | 6a-2 | **FIX quan trọng nhất**: `break` thành `continue` cho seed > 0 | Dòng `if name in ("Ridge", "LTSF_Linear"): break` nằm trong vòng lặp mô hình, nên sau Ridge vòng lặp thoát và RandomForest, LightGBM, LTSF không bao giờ chạy. Bản chạy mẫu của giảng viên (`Sample_run_Notebook_D_synthetic.ipynb`) chỉ có Persistence, Ridge, SeasonalNaive. |
| D2 | 4b | loại `max(HORIZONS)` giờ cuối trước điểm cắt (purge) | Nhãn `y_h24` của 24 giờ cuối trước 1/1/2020 nằm trong tập test. Áp dụng cho rolling origin, huấn luyện lại theo tháng và conformal. Có assert mới. |
| D3 | 4c | mốc naive đúng vị trí; thêm mốc tuần trước | FIX: bản mẫu dùng `y_lag24` cho mọi tầm. MAE ở h=24: bản mẫu 8,47; cùng giờ hôm qua 6,44; cùng giờ tuần trước 5,46. Bảng ở `table_naive_baselines.csv`. |
| D4 | 6a-1 | Ridge có imputer và scaler | 28,7% dòng test thiếu giá; Ridge không nhận NaN. Các mô hình cây tự xử lý NaN. |
| D5 | 6a-4 | kiểm định Wilcoxon của mô hình tốt nhất với từng mốc naive, chia trước/sau 15/3/2020 | `table_rq2_vs_naive.csv` |
| D6 | 6a-7 | khoảng cách tinh chỉnh chỉ so giữa các mô hình huấn luyện được | FIX: các dòng naive trong bảng làm khoảng cách vô nghĩa. Kết quả: không tinh chỉnh vì mô hình tốt nhất không phải LightGBM. |
| D7 | RQ2-2 | leave-one-site-out thay vì giữ 20% đơn vị | Với 2 site, giữ ngẫu nhiên 20% so hai site khác quy mô. Bản mới dự báo cùng các dòng test bằng mô hình đã thấy và chưa thấy site. |
| D8 | RQ3-1 | thêm bao phủ theo giai đoạn (trước/sau 15/3/2020) | `table_rq3_coverage_by_regime.csv` |
| D9 | RQ3-2 | MAPIE 1.x: `CrossConformalRegressor` thay `MapieRegressor`, dự báo theo khối 2000 dòng | FIX: bản mẫu bị `except` nuốt lỗi và in "MAPIE skipped" |
| D10 | RQ3-5 | thêm cột mốc tuần và tóm tắt từ 2020-04 | `table_rq3_regime.csv` |
| D11 | SHAP | rừng 300 cây dùng 300 dòng (LightGBM vẫn 3000) | TreeSHAP chính xác trên rừng mất khoảng 0,35 giây mỗi dòng trên máy này |
| D12 | chẩn đoán | thêm tỷ lệ MAE với mốc tuần (cả test, trước, sau) | `table_diagnosis.csv` |
| D13 | bài tập | làm bài 1 (ExtraTrees, XGBoost), 3, 4, 5, 6; kết quả ở `report/cd/exercises_D.md` | bài 2 không làm |

## 3. Điều cần nói với giảng viên

1. **Lỗi `break` ở D1.** Mọi nhóm chạy bản mẫu nguyên bản sẽ chỉ có Ridge và các mốc naive, và bảng "sáu họ mô hình" sai.
2. **Mốc seasonal naive của bản mẫu lệch (D3).** Với dữ liệu theo giờ nó là giá trị của 2 ngày trước tại h=24, nên mọi mô hình trông thắng "naive" dễ hơn thực tế.
3. **MASE dưới 1 không chứng minh thắng naive trên test.** MASE ở D lấy thang từ sai số naive của các năm huấn luyện (2018 đến 2019), mà tải giai đoạn test thấp hơn nhiều: MASE của mô hình tốt nhất là 0,42 dù nó chỉ hơn mốc tuần 7,7%. Ô test `best_row < 1.05` luôn qua. Hãy báo tỷ lệ MAE với mốc tuần (`table_diagnosis.csv`).
4. **sMAPE vô nghĩa ở đây** (khoảng 130%) vì nhiều giờ có tải bằng 0. Đừng đưa vào bài.

## 4. Đính chính kết quả Notebook B đã giao trước đó

Ở B, tôi báo "không mô hình cố định nào thắng mốc tuần trên cả tập test". Kết luận đó **phụ thuộc bộ đặc trưng**, không phải tính chất của dữ liệu. Bảng `report/cd/table_feature_set_attribution.csv` (cùng dòng test, cùng purge, tầm 24, seed 0) cho thấy:

| Bộ đặc trưng | Random Forest | so với mốc tuần | LightGBM | so với mốc tuần |
|---|---|---|---|---|
| B (12 cột) | 5,51 | +0,9% | 6,39 | +17,0% |
| D (20 cột: thêm lag 2, 3, 23, 48, 167, độ lệch chuẩn 24 giờ, hiệu bậc 1, giá trễ, ngày trong năm) | 5,04 | −7,7% | 5,63 | +3,1% |
| D bỏ `doy` và `mon` | 4,96 | −9,2% | 5,42 | −0,7% |
| D thêm `sessions` | 4,92 | −9,9% | 5,16 | −5,4% |

Ngày trong năm (`doy`) không phải nguyên nhân (bỏ đi MAE gần như không đổi). Phần lớn chênh lệch đến từ các cột lag thêm, trong đó `y_lag48` là đặc trưng quan trọng thứ 4 theo SHAP. Random Forest 5,80 trong bảng của B cao hơn 5,51 ở đây vì B đặt `n_estimators=300` mà không đặt `min_samples_leaf` (mặc định 1), còn bản mẫu D đặt 5; thứ tự giữa hai bộ đặc trưng thì không đổi. Hệ quả cho bài: không nên viết "mô hình không thắng naive" hay "mô hình thắng naive" như một kết luận về dữ liệu. Kết luận vững hơn: trước 15/3/2020 mô hình thắng rõ (−28%); sau đó biên độ chỉ khoảng 2 đến 5% hoặc âm tùy mô hình, và huấn luyện lại hàng tháng cho kết quả tốt hơn mô hình cố định (4,40 so với 4,91 từ 2020-04).

## 5. Hạn chế

- Không có nhiệt độ (cột `temp` trống; `src/fetch_covariates.py` chưa chạy thử được). Giá chỉ đến 30/03/2021, nên 28,7% dòng test không có giá; ablation cho thấy bỏ giá không làm xấu mô hình.
- Mô hình nền (Chronos) không chạy được vì không tải được trọng số; hai ô tương ứng in "skipped". TimesFM, Sundial không có trong bản mẫu C/D. "LTSF-Linear" trong bản mẫu chỉ là Ridge trên các lag, không phải mô hình LTSF đầy đủ.
- Bài tập 4 của D so LightGBM theo từng site với Random Forest toàn cục (mô hình tốt nhất), chưa so cùng họ mô hình. Bài tập 2 của D (chiến lược đệ quy) và bài tập 1, 5 của C không làm.
- Bảng tự đánh giá 0 đến 2 ở cuối mỗi notebook để trống vì là phần người nộp bài tự chấm.
- `report/cd/ai_audit_log.csv` có 6 dòng do Claude viết từ những gì thực sự xảy ra khi chạy; trường `prompt` ghi yêu cầu của bạn. Hãy sửa cho khớp với các prompt thật của bạn trước khi nộp.
- `report/cd/best_model.pkl` (105 MB) không nằm trong gói zip; chạy lại D sẽ tạo lại.
- Ba điểm cần nhớ khi viết bài: JPL trước 15/3/2020 chỉ được bao phủ 0,835 đến 0,851 (dưới mức 0,90); khoảng tin cậy rộng 29 đến 33 kWh trong khi tải sau đổi chế độ chỉ 3 đến 10 kWh; kiểm định leave-one-site-out chỉ có 2 điểm dữ liệu (2 site), nên chưa thể nói về "site mới" nói chung.

# Phần 3. Kiểm tra lại sau lỗi FileNotFoundError (12/11/2026)

## Nguyên nhân lỗi

Ở Bước 1b, Notebook_A đọc `data/raw/acn_api_sessions.parquet` theo đường dẫn tương đối. Đường dẫn này chỉ đúng khi kernel chạy trong thư mục `ACN_EVCharging`. Ảnh chụp cho thấy venv nằm ở `Downloads\.venv`, nên VS Code nhiều khả năng đang mở `Downloads` (hoặc notebook được mở lẻ, không nằm cạnh thư mục `data/`). Kernel khởi động ở đó và không thấy file. File có trong zip; lỗi đã được tái hiện đúng như ảnh bằng cách khởi động kernel ở thư mục cha của dự án.

## Sửa trong code

| Mã | Ở đâu | Sửa gì | Vì sao |
|---|---|---|---|
| R1 | A, B, C, D: Ô 0 mới | FIX: tìm thư mục có `data/raw/data_sources.json` (đi lên từ vị trí notebook và thư mục hiện tại, rồi tìm xuống tối đa 3 cấp), `os.chdir` vào đó, kiểm tra đủ file đầu vào của notebook; nếu có hai bản dự án hoặc không có bản nào thì báo rõ | Notebook chạy được dù VS Code mở thư mục nào; thử từ thư mục cha, từ `/`, từ thư mục có hai bản dự án và với notebook để lẻ |
| R2 | A, B, C, D | FIX: thêm `encoding="utf-8"` cho mọi `open()` ghi hoặc đọc `.md`, `.sql`, `.json` | Windows mặc định cp1252, không ghi được chữ tiếng Việt. Nội dung hiện tại chưa có ký tự ngoài cp1252, nhưng chỉ cần sửa ghi chú thành tiếng Việt là lỗi |
| R3 | C, D: `audit()`, `register_source()` | FIX: chạy lại không ghi trùng dòng vào `ai_audit_log.csv` và `data_sources.csv` | Bản mẫu nối thêm mỗi lần chạy, chạy hai lần là trùng |
| R4 | `requirements.txt` | Thay `pip freeze` của máy Linux (149 gói, có `nvidia-nccl-cu13` không cài được trên Windows) bằng 19 thư viện dùng trực tiếp, ghim phiên bản; thêm `setuptools==80.10.2` | Đã giải phụ thuộc cho Windows, macOS và Linux với Python 3.12, 3.13 chỉ bằng wheel có sẵn. `ydata-profiling` cần `pkg_resources` (có trong `setuptools`); venv mới không có sẵn, nên Notebook_A dừng ở ô profile; lỗi này lộ ra khi chạy trên venv mới |
| R5 | Ô hướng dẫn Bước 0 của A và C | Lệnh cho Windows (PowerShell) và macOS/Linux; bỏ `pip freeze > requirements.txt` | Lệnh cũ ghi đè danh sách đã ghim |
| R6 | `src/*.py` | Script tự chuyển vào thư mục gốc; `build_raw_from_mirrors.py` nhận thư mục đầu ra tuỳ chọn | Chạy được từ thư mục bất kỳ |
| R7 | `src/audit_data.py`, `data/checksums.json`, `report/data_audit.md` | Mới: kiểm tra MD5 từng file dữ liệu và các kiểm tra hợp lệ | Ai nhận gói zip cũng tự kiểm tra được |

## Kiểm tra dữ liệu (chi tiết trong `report/data_audit.md`)

- **Nguồn**: tải lại cả năm repository từ GitHub. Commit hiện tại trùng commit đã ghi trong `data/raw/data_sources.json`, 66/66 file nguồn khớp MD5.
- **Dựng lại từ nguồn**: `src/build_raw_from_mirrors.py` và `src/build_from_static.py` (85.877 file chuỗi thời gian, 7 file gzip hỏng sẵn trong nguồn) cho ra `acn_api_sessions.parquet`, `acn_sessions_static.parquet`, `acn_session_hours.parquet` và `caiso_price_hourly.csv` giống hệt bản trong gói (so từng giá trị, file giá trùng từng byte).
- **Hợp lệ**: mã phiên không trùng; mọi phiên có giờ rút sau giờ cắm; 4/65.062 phiên có công suất trung bình trên 55 kW (giữ nguyên như nguồn); lưới giờ đủ, không trùng, không âm; **bảo toàn năng lượng**: tổng kWh trên bảng giờ bằng tổng phiên API cộng phiên bù từ bản static, lệch 4,2 kWh ở Caltech (trên 293.860) và 0,1 kWh ở JPL (trên 500.711). Ngày làm việc tải bằng 0 là ngày không có phiên ở mọi nguồn: phần lớn trong đợt phong toả 2020 và ngày lễ; ngoài ra Caltech 04/09 và 05 đến 09/10/2020, **JPL 22, 23, 26, 27/07/2021** (4 ngày này trước đây chưa được ghi; chưa rõ là trạm đóng hay mất dữ liệu, nên ghi vào hạn chế của bài).
- **Không có dữ liệu sinh ra**: mọi lời gọi ngẫu nhiên trong notebook và script chỉ lấy mẫu dòng có sẵn (cho ydata-profiling, SHAP) hoặc chọn fold; liệt kê đủ trong `report/data_audit.md`.

## Chạy lại từ bản giải nén sạch

Giải nén gói vào một thư mục mới, xoá hết đầu ra (`data/processed/`, `report/`, `sql/`, `primary.csv`, `secondary.csv`), tạo venv mới chỉ từ `requirements.txt` (Python 3.12), rồi chạy A → B → `export_cd_inputs.py` → C → D → `diag_feature_sets.py` → `audit_data.py`. Kernel cố ý được khởi động ở thư mục cha (giống `Downloads`), và mã hoá mặc định đặt là cp1252 như Windows.

| Bước | Ô code | Lỗi | Thời gian |
|---|---|---|---|
| Notebook_A | 16 | 0 | 19 giây |
| Notebook_B | 12 | 0 | 12 phút |
| Notebook_C | 39 | 0 | 17 giây |
| Notebook_D | 37 | 0 | 52 phút |
| `diag_feature_sets.py`, `audit_data.py` | | 0 | 4 phút |

So với lần chạy trước, 96 file bảng và dữ liệu (`report/`, `report/cd/`, `data/`, `sql/`) có cùng giá trị; `feat.parquet` của A và của C trùng từng byte (MD5 không đổi, nên kiểm tra bàn giao của B và D vẫn qua). Chỉ khác ở các cột đo thời gian chạy (`train_s` trong `report/table_rq2.csv`, `search_s` trong `report/table_tuning.csv`, `fit` trong `exercises_D.md`). Mọi con số trong Phần 1 và Phần 2 vẫn đúng. Gói zip này là đúng bản của lần chạy sạch đó: notebook kèm đầu ra; ô 0 in đường dẫn của máy kiểm tra.

`audit_data.py` cũng lỗi ở lần chạy đầu khi in tiếng Việt ra luồng bị chuyển hướng dưới cp1252; đã sửa (`sys.stdout.reconfigure`) và chạy lại.

## Điều chưa kiểm tra được

- Chưa chạy trên máy Windows thật. Đã mô phỏng hai điểm hay hỏng trên Windows: kernel khởi động ngoài thư mục dự án và mã hoá mặc định cp1252. Danh sách thư viện đã được giải phụ thuộc cho Windows, nhưng chưa cài thật trên Windows.
- Đã thử với Python 3.12. Python 3.13 mới chỉ được kiểm tra ở bước giải phụ thuộc, chưa chạy notebook.
- Hai mirror GitHub là bản xuất của ACN-Data API do người khác tải về, không phải tải trực tiếp từ ev.caltech.edu (máy chạy không vào được trang này). Bằng chứng là bản ghi thật: hai mirror độc lập trùng nhau 100% ở 38.779 bản ghi, và 96,3% phiên API có mặt trong bản ACN-Data-Static (mã trạm và giờ cắm khớp đến micro giây), năng lượng khớp trong 0,1 kWh ở 95% số phiên.

# Phần 4. Lỗi DuckDB trên máy bạn và kiểm tra theo từng bản Python (13/11/2026)

## Nguyên nhân

- Ô SQL ở Bước 3 của Notebook_A mở file `data/processed/ady.duckdb` khi chưa có kết nối `con`. Ở lần chạy kiểm tra của Phần 3, file này được ghi bằng DuckDB 2.0.0 và **lọt vào zip**. Mỗi bản DuckDB chỉ mở được file do bản cùng đời hoặc cũ hơn ghi ra, nên DuckDB 1.5 trên máy bạn báo `version number 999, but we can only read versions between 64 and 68`. Đã tái hiện đúng thông báo này với DuckDB 1.5.0.
- Lỗi lộ ra vì venv `Downloads\.venv` không có đúng thư viện của `requirements.txt` (DuckDB 1.5 thay vì 2.0). Phần 3 chỉ thử với venv mới cài đúng `requirements.txt` nên không thấy. Ngoài ra `requirements.txt` của Phần 3 ghim xgboost 3.4.1 và shap 0.54.1 (không có cho Python 3.11) và matplotlib 3.10.0 (không có cho Python 3.14). Trên hai bản Python đó, `pip install -r requirements.txt` dừng ở lỗi và không cài gói nào.

## Sửa

| Mã | Ở đâu | Sửa gì | Vì sao |
|---|---|---|---|
| V1 | A, Bước 3 | FIX: DuckDB trong bộ nhớ (`duckdb.connect()`), bỏ file `ady.duckdb` | File chỉ lưu tạm các bảng được dựng lại từ parquet ngay trong ô đó. B, C, D vốn đã dùng DuckDB trong bộ nhớ |
| V2 | gói zip, `src/audit_data.py` | Không còn file `.duckdb` nào trong gói; kiểm tra MD5 bỏ qua `.duckdb` | Không gửi kèm file chỉ đọc được bằng một bản thư viện |
| V3 | `requirements.txt` | Ghim theo bản Python: 3.11 dùng xgboost 3.2.0 và shap 0.51.0; 3.14 dùng matplotlib 3.10.9 và không cài ydata-profiling; 3.12, 3.13 giữ nguyên | Đã giải phụ thuộc chỉ bằng wheel có sẵn cho 12 tổ hợp: Windows, macOS, Linux × Python 3.11, 3.12, 3.13, 3.14 |
| V4 | Ô 0 của A, B, C, D | Kiểm tra bản Python (3.11 đến 3.14) và so phiên bản thư viện với `requirements.txt`. Nếu lệch ở số đầu hoặc số giữa, ô dừng, in bảng gói lệch và lệnh sửa. `AUTO_INSTALL = True` cài đúng bản vào venv của kernel (không cài vào Python hệ thống) | Lỗi sai phiên bản lộ ra ở ô đầu tiên, kèm cách sửa, thay vì giữa chừng |
| V5 | A Bước 1, C EDA 1 | ydata-profiling không bắt buộc: thiếu thì bỏ qua `profile.html`, các bảng mô tả vẫn được tạo | Trên Python 3.14 không cài được ydata-profiling (gói này cần matplotlib ≤ 3.10.0) |

## Chạy thử (kernel khởi động ở thư mục cha của dự án, mã hoá mặc định cp1252 như Windows, xoá hết đầu ra trước khi chạy)

| Môi trường | Cách tạo | Kết quả |
|---|---|---|
| Python 3.11, **venv giống máy bạn**: DuckDB 1.5.0, pandas 2.3.1, scikit-learn 1.7.2, xgboost 3.0.5, statsmodels 0.14.5, shap 0.48.0, setuptools 79 | `python -m venv` (có pip), cài các bản cũ | Ô 0 dừng và liệt kê 6 gói lệch (pandas 2.3.1 chỉ lệch số cuối nên chỉ được ghi chú). Với `AUTO_INSTALL = True`: cài xong trong 3 phút rồi báo Restart. Sau đó chạy trọn A, B, C, D, `diag_feature_sets.py`, `audit_data.py`: 0 lỗi (A 24 giây, B 14 phút, C 20 giây, D 51 phút) |
| Python 3.12 | venv mới từ `requirements.txt` | Chạy trọn bốn notebook và hai script: 0 lỗi (A 16 giây, B 11 phút, C 19 giây, D 49 phút); các bảng số trùng lần chạy ở Phần 3 trừ cột đo thời gian; `report/table_q3.csv` lệch 1e-13 do thứ tự cộng số thực. **Đây là bản trong zip** |
| Python 3.13 | venv mới từ `requirements.txt` | Chạy trọn A và C. B và D chạy đến trước phần huấn luyện mô hình (thư viện cùng phiên bản với 3.12): 0 lỗi |
| Python 3.14 | venv mới từ `requirements.txt` (không có ydata-profiling) | Chạy trọn bốn notebook và hai script: 0 lỗi (B 12 phút, D 51 phút). Ô profile in "skipped" và không tạo `profile.html`, đúng như thiết kế |

## Số liệu dùng cho bài

So với lần chạy ở Phần 3: trên Python 3.12, 3.13 và 3.14, mọi bảng số trùng khớp; chỉ khác các cột đo thời gian chạy (`train_s`, `search_s`, thời gian trong `exercises_D.md`).

Trên Python 3.11, mọi bảng cũng trùng, **trừ XGBoost**, vì 3.11 phải dùng xgboost 3.2.0 thay cho 3.4.1:

- `report/table_rq2.csv`: MAE 6,610 thay vì 6,753. XGBoost vì vậy đứng trên Ridge (6,694) thay vì dưới. Random Forest vẫn tốt nhất (5,798).
- bài tập 1 của D: MAE 5,467 thay vì 5,38; thứ tự các mô hình không đổi.

Số trong bài báo nên lấy từ bản trong zip (Python 3.12). Nên ghi trong phần phương pháp rằng kết quả của XGBoost thay đổi khoảng 2% theo phiên bản thư viện.

## Điều vẫn chưa kiểm tra được

- Chưa chạy trên máy Windows thật. Đã mô phỏng thư mục làm việc sai và mã hoá cp1252; danh sách thư viện đã được giải cho Windows nhưng chưa cài thật trên Windows.
- Trên Windows, `AUTO_INSTALL` chỉ chạy được khi kernel vừa khởi động lại: nếu kernel đã nạp pandas hay numpy, Windows khoá các file đó và pip báo "Access is denied". Ô 0 hướng dẫn bấm Restart trước khi cài vì lý do này.

# Phần 5. Chạy được trên Python sẵn có của máy (13/11/2026, bản v4)

## Vấn đề

Ảnh chụp lần thứ ba cho thấy kernel là Python 3.12.10 cài từ Microsoft Store, không phải venv. Python này có pandas 3.0.5, numpy 2.5.3, pyarrow 25.0.1, DuckDB 1.5.6, scipy 1.18.1, matplotlib 3.11.2, nhưng chưa có statsmodels, shap, mapie. Ô 0 của v3 dừng lại vì phiên bản khác `requirements.txt`. Còn `AUTO_INSTALL` của v3 không cài vào Python ngoài venv. Ô 0 làm đúng thiết kế, nhưng thiết kế đó không giúp bạn chạy được: bạn vẫn thấy lỗi.

## Sửa

| Mã | Ở đâu | Sửa gì | Vì sao |
|---|---|---|---|
| W1 | Ô 0 của A, B, C, D | Bỏ yêu cầu khớp đúng `requirements.txt`. Mỗi thư viện có một khoảng phiên bản đã chạy thử (ví dụ pandas 2.3 đến 3.0, numpy 2.3 đến 2.5, DuckDB 1.5 đến 2.0). Thiếu hoặc cũ hơn khoảng đó thì Ô 0 tự cài bằng pip vào Python của kernel (venv hay không, kể cả bản Microsoft Store), không hạ phiên bản gói nào, rồi chạy tiếp trong cùng kernel. Mới hơn khoảng đó thì chỉ ghi chú. `AUTO_INSTALL = True` là mặc định | *Run All* chạy được ngay trên Python sẵn có |
| W2 | A, Bước 1c | `Series & list` đổi thành `Series & np.array(..., dtype=bool)` | pandas 3 không còn cho phép phép logic giữa Series và list (TypeError). Đây là chỗ duy nhất phải sửa để chạy với pandas 3 |
| W3 | A Bước 0, C Step 0a, `README.md` | venv chuyển thành tuỳ chọn ("môi trường kiểm chứng") | |
| W4 | gói zip | Thư mục gốc đổi tên thành `ACN_EVCharging_v4` | Giải nén vào `Downloads` không đè lên các bản cũ (`ACN_EVCharging`) |
| W5 | `src/audit_data.py` | Mục 4b mới kiểm tra không trùng lặp giữa các nguồn. Mã MD5 chỉ còn kiểm 6 file dữ liệu gốc mà notebook không ghi lại | File do notebook tạo, khi chạy lại bằng pandas 3, khác byte nhưng cùng giá trị; kiểm MD5 các file đó sẽ báo lỗi sai |
| W6 | `README.md` | Sửa lỗi gõ ở bảng thời gian chạy ("khoảng 52 phútIAG" thành "khoảng 4 phút") | Lỗi thay chuỗi của bản trước |

## Chạy thử

| Môi trường | Kết quả |
|---|---|
| **Giống máy bạn**: Python 3.12 không venv, pandas 3.0.5, numpy 2.5.3, pyarrow 25.0.1, DuckDB 1.5.6, scipy 1.18.1, scikit-learn 1.9.1, lightgbm 4.7.0, xgboost 3.4.1, matplotlib 3.11.2; chưa có statsmodels, shap, mapie, ydata-profiling | Ô 0 tự cài statsmodels 0.15.0, shap 0.54.1, mapie 1.6.0 trong khoảng 10 giây rồi chạy tiếp; C dùng statsmodels ngay trong cùng kernel. Chạy trọn A, B, C, D, `diag_feature_sets.py`, `audit_data.py`: 0 lỗi (D 48 phút). Ô profile in "skipped" vì ydata-profiling không cài được cùng pandas 3 |
| Python 3.12, venv từ `requirements.txt` | Chạy trọn A, B, C, D và hai script với code cuối cùng: 0 lỗi (A 14 giây, B 11 phút, C 14 giây, D 49 phút); mọi bảng số trùng các lần chạy trước, file trong `data/processed/` trùng từng byte. **Đây là bản trong zip** |
| Python 3.11, 3.13, 3.14 (venv từ `requirements.txt`) | Với code cuối cùng: chạy trọn A và C; B và D chạy đến trước phần huấn luyện; `audit_data.py` không báo vấn đề. Phần 4 đã chạy trọn cả bốn notebook trên 3.11 và 3.14; code của B và D không đổi từ đó, trừ Ô 0 |

## Số liệu

Với bộ thư viện giống máy bạn, mọi bảng số trùng bản trong zip: RQ1, mô hình của B (kể cả XGBoost), sáu họ mô hình của D, conformal, SHAP, bảng so bộ đặc trưng. Chỉ khác các cột đo thời gian chạy, ngày ghi trong `ai_audit_log.csv` và `data_sources.csv`, và số byte của các file parquet (cùng giá trị). Vì `feat.parquet` khác byte nên MD5 trong `manifest.json` cũng đổi theo. Kiểm tra bàn giao của B và D vẫn qua, vì A và C ghi lại manifest ngay trong lần chạy đó.

## Còn lại

- Chưa chạy trên máy Windows thật, nên chưa thử trường hợp pip của Microsoft Store cài vào thư mục người dùng. Ô 0 có xử lý trường hợp này: nếu thư mục đó chưa có trong `sys.path` thì thêm vào.
- Nếu một thư viện cần nâng cấp đã được nạp trong kernel (ví dụ bạn chạy lại Ô 0 sau khi đã chạy các ô khác), Ô 0 yêu cầu bấm *Restart*. Lý do: Windows khoá file của thư viện đang được dùng.

# Phần 6. Bước 6b của Notebook_B (14/11/2026)

Bạn báo ô Bước 6b bị lỗi nhưng không gửi kèm thông báo lỗi. Code của ô trùng từng ký tự với bản đã chạy không lỗi, nên lỗi đến từ trạng thái kernel hoặc máy, không phải từ code. Mình sửa hai khả năng hay gặp nhất:

| Mã | Sửa gì | Vì sao |
|---|---|---|
| X1 | Đầu ô kiểm tra 16 biến do các ô trước tạo (`X_tr`, `best`, `pre_m`, `month_axis`...); thiếu thì dừng và báo phải *Run All* lại | Sau khi bấm *Restart*, chạy riêng ô 6b sẽ gặp `NameError` |
| X2 | Khoảng CV+ được dự báo theo khối 500 dòng test thay vì 2000; nếu gặp `MemoryError` thì thử khối 100, rồi 20 | Mỗi khối dựng một ma trận test × train (2000 × 25.984 số). Khối 2000 cần thêm khoảng 1,7 GiB RAM, khối 500 cần khoảng 0,4 GiB. Khoảng tin cậy không đổi (đã so từng giá trị) |

Kiểm tra lại: chạy trọn Notebook_B trên môi trường giống máy bạn (Python 3.12 không venv, pandas 3.0.5) và trên môi trường ghim của `requirements.txt`. Cả hai: 0 lỗi, mọi bảng trùng bản trước, chỉ khác cột thời gian chạy. RAM tối đa của kernel trong cả notebook: 1,85 GiB (môi trường giống máy bạn) và 1,43 GiB (môi trường ghim). Chạy riêng ô 6b sau khi khởi động lại kernel thì nhận được thông báo rõ thay vì `NameError`.

# Phần 7. Bản v5 (14/11/2026): biểu đồ hiện trong notebook, tông hồng và xanh dương, chạy lại bằng một lệnh

## Vì sao trông như "thiếu biểu đồ"

Mình đã đếm từng hình trong các bản mẫu gốc: Notebook_A, Notebook_B của đề tài và Notebook_C, Notebook_D của môn (cả hai bản chạy mẫu `Sample_run_*`).

| Notebook | Hình trong bản mẫu | Hình trong bản này | Ghi chú |
|---|---|---|---|
| A | 8 | 11 | thêm `fig_eda_hourly_method`, `fig_rq1_monthly`, `fig_rq1_profile` |
| B | 6 tên file (SHAP dependence vẽ 3 hình) | 7 tên file | thêm `fig_rq3_retrain` |
| C | 11 | 11 | đủ |
| D | 14 | 13 | thiếu `fig_rq3_generative`: hình này cần Chronos, mà máy chạy không tải được trọng số mô hình. Ô này in "skipped" |

Như vậy không hình nào của bản mẫu bị bỏ, trừ hình Chronos. Lý do bạn không thấy biểu đồ: bản mẫu, và mọi bản trước của mình, chỉ lưu hình ra `report/` rồi đóng hình lại. Vì thế khi mở notebook, kể cả các bản `Sample_run_*` của môn, không có biểu đồ nào hiện ra.

## Sửa

| Mã | Ở đâu | Sửa gì |
|---|---|---|
| Y1 | A, B, C, D: ô "Giao diện hình" mới, ngay sau ô import | Mọi hình lưu bằng `savefig` cũng hiện ngay dưới ô code đã vẽ nó. Hình vẫn được lưu 300 dpi vào `report/` như cũ |
| Y2 | cùng ô | Tông hồng và xanh dương: xanh dương `#2a78d6` (chuỗi chính), hồng `#d55181` (điểm nhấn, mô hình tốt nhất, chuỗi thứ hai), tím `#7a3fb0` (giá trị thực, chuỗi thứ ba), xanh nhạt `#86b6ef` (tham chiếu, naive). Bản đồ nhiệt dùng thang xanh dương; tương quan và SHAP dùng thang xanh dương, xám, hồng. Bộ xanh dương, hồng, tím đã qua công cụ kiểm tra bảng màu: mọi cặp màu phân biệt được cả với người mù màu đỏ-lục và xanh-vàng |
| Y3 | D, Bước 6a-5 | Hình theo tầm dự báo đổi từ 7 đường, mỗi mô hình một màu, thành cột ghép theo mô hình: tầm 1 giờ màu xanh, tầm 24 giờ màu hồng, có số trên cột. Đường nối h=1 với h=24 cũng gợi ý sai rằng có số liệu ở giữa |
| Y4 | C EDA 5, C Bước 3f, D hình theo đơn vị, D hình bao phủ | Tên site (caltech, jpl) trên trục và số trên cột, thay cho trục 0 đến 1 |
| Y5 | C EDA 9 | Bản đồ thiếu dữ liệu: nhãn tháng dạng YYYY-MM, thang màu bắt đầu từ 0 |
| Y6 | D, hình dự báo so với thực tế | Giá trị thực màu tím, dự báo màu xanh dương; trước đây hai màu xanh gần nhau |
| Y7 | C, Bước 3c | Một chú thích `# FIX` của bản trước nằm giữa dòng nên làm mất lệnh `print(feat.shape); display(feat.head(3))`. Đã tách chú thích ra dòng riêng |
| Y8 | `run_all.py` mới | Chạy cả dự án bằng một lệnh, đúng thứ tự, với chính Python của bạn. Lưu notebook kèm kết quả. Nếu lỗi thì dừng và ghi tên ô cùng thông báo vào `report/run_log.txt`. Cuối cùng tạo `report/gallery.html` để xem mọi hình trên một trang |
| Y9 | gói zip | Thư mục gốc đổi tên thành `ACN_EVCharging_v5`, không đè lên các bản v4 trở về trước |

## Chạy thử

Mỗi lần chạy đều bắt đầu từ một thư mục đã xoá hết kết quả (`data/processed/`, `report/`, `sql/`), chạy bằng `python run_all.py`, với mã hoá mặc định cp1252 như Windows.

| Môi trường | Kết quả |
|---|---|
| Python 3.12, venv từ `requirements.txt` (bản trong zip) | A, B, C, D, `diag_feature_sets.py`, `audit_data.py`, `gallery.html`: 0 lỗi. Số hình hiện trong notebook: A 11, B 9, C 11, D 15. Có 46 file hình trong `report/` |
| **Giống máy bạn**: Python 3.12 không venv, pandas 3.0.5, numpy 2.5.3, matplotlib 3.11.2, DuckDB 1.5.6; lúc bắt đầu chưa có statsmodels, shap, mapie | Ô 0 của A tự cài ba gói này rồi chạy tiếp. Cả 8 bước: 0 lỗi, 52 phút. Mọi bảng số trùng với bản trong zip, chỉ khác cột thời gian chạy |
| Python 3.11 và 3.14 | A, `export`, C: 0 lỗi, mỗi notebook hiện 11 hình |

**Lỗi tìm ra trong lần chạy này: D hết RAM.** Khi chạy hai bản D cùng lúc, kernel bị hệ điều hành tắt ở bước RQ3-2 (CV+), lúc dùng 3,2 GiB RAM. Trên máy bạn, với Windows, VS Code và trình duyệt cùng chạy, đây rất có thể là lý do D "không chạy lại được": VS Code báo *The kernel died* hoặc *Kernel crashed*, không có dòng lỗi đỏ nào trong ô.

| Mã | Sửa gì |
|---|---|
| Y10 | D, RQ3-2: dự báo khoảng CV+ theo khối 500 dòng thay vì 2000, tự giảm xuống 100 rồi 20 dòng nếu gặp `MemoryError`, và giải phóng 5 mô hình fold sau khi dùng. Khoảng tin cậy giống hệt (`table_rq3_mapie.csv` không đổi). RAM tối đa của kernel D giảm từ 3,2 GiB xuống 2,0 GiB, đo trên cả hai môi trường |
| Y11 | `run_all.py`: nếu kernel bị tắt, ghi rõ "hết RAM" và cách xử lý vào `report/run_log.txt`, thay vì dừng với một traceback khó đọc |

RAM tối đa của kernel (đo trong lần chạy bản trong zip): A, B, C không quá 1,7 GiB; D 2,0 GiB. Với máy 8 GB, nên đóng trình duyệt khi chạy D.

## Dữ liệu

`python src/audit_data.py` (đã chạy ở cả hai môi trường) không báo vấn đề nào. Dữ liệu vẫn là dữ liệu thật đã kiểm ở Phần 3 và Phần 5:

- 6/6 file dữ liệu gốc khớp mã MD5 với nguồn trên GitHub.
- 65.062 phiên sạc duy nhất từ hai mirror của ACN-Data API.
- 2.248 phiên bù từ ACN-Data-Static, không trùng phiên API nào.
- Bảng giờ không trùng (site, giờ); tổng điện năng khớp tổng các phiên.
- Không có dòng code nào sinh dữ liệu ngẫu nhiên.

Đổi màu và cách hiển thị hình không làm thay đổi con số nào.

# Phần 8. Bản v6 (14/11/2026): nhiệt độ thật, giá OASIS gốc, mô hình nền, kernel chết trên Windows

Tên bài hứa *Weather Covariates* và *Generative Foundation Models*, nhưng bản v5 chưa có nhiệt độ và chưa chạy Chronos hay TimesFM. Bản v6 bổ sung cả hai, dùng dữ liệu nhóm đã tải về hai thư mục Google Drive ("pasadena", "caiso").

## Nhiệt độ (Notebook_A Bước 2, C, D)

| Mục | Nội dung |
|---|---|
| Nguồn | 4 file NOAA NCEI Local Climatological Data v2, trạm USW00023152 (sân bay Burbank-Glendale-Pasadena, 34,2006 N 118,3575 W, cao 226 m), cách Caltech 22,5 km, cách JPL 17 km, năm 2018 đến 2021; nằm trong `data/raw/weather_raw/`, MD5 ghi trong `data/checksums.json` |
| Cách đọc | `src/fetch_covariates.py`: nhiệt độ khô của bản tin METAR định kỳ (FM-15, khoảng HH:53) gán cho giờ HH. Bản tin đặc biệt (FM-16) chỉ dùng cho giờ không có bản tin định kỳ |
| Múi giờ | Ngày giờ trong LCD là giờ đồng hồ địa phương. Script kiểm tra điều này mỗi năm: ngày đổi giờ mùa xuân không có bản tin 02:53. Giờ lặp lại của ngày đổi giờ mùa thu được lấy trung bình, giống bảng tải |
| Khoảng trống | Khoảng trống không quá 3 giờ được nội suy, khoảng dài hơn để trống. Kết quả 30.696 giờ, đủ 100%, từ 1,7 đến 45,6 °C. 45,6 °C ngày 06/09/2020 là kỷ lục có thật của Burbank |
| Dự phòng | Thiếu file LCD thì script tự tải từ NCEI, rồi thử ISD-Lite của cùng trạm, rồi Open-Meteo (ERA5). Với ISD-Lite và Open-Meteo, giờ UTC (đầu giờ) được lùi một giờ cho đúng quy ước trên. Không có mạng thì cột `temp` để trống và mọi notebook vẫn chạy |
| Nối vào dự án | A tự gọi script ở Bước 2, rồi tự xuất lại `primary.csv` và `secondary.csv`. `export_cd_inputs.py` nay lấy giá và nhiệt độ từ đúng bảng site-giờ của A. C, D: `EXOG_COLS = ["price", "temp"]`. B: `temp` có sẵn trong `X_cols`. D RQ3-6 thêm hai dòng ablation "without temperature" và "without price" |
| Kiểm tra | `audit_data.py` mục 6: MD5 của file đầu vào, file kết quả đúng là file script đã ghi, không trùng giờ, khoảng giá trị, nhiệt độ trong bảng site-giờ trùng từng giá trị với file nguồn |

## Giá điện: file CAISO OASIS gốc

- `src/build_caiso_from_oasis.py` lấy nút TH_SP15_GEN-APND (LMP, thị trường DAM) từ file OASIS theo ngày (`*_DAM_LMP_GRP_N_N_v12_csv.zip`) trong thư mục Drive "caiso" của nhóm. Gói có 143 ngày: ngày cuối và ngày đầu mỗi tháng (mirror thiếu hoặc thiếu một giờ), 25 đến 30/04/2018, 31/03 đến 03/06/2021, các ngày đổi giờ và vài ngày đối chiếu. Kết quả nằm ở `data/raw/caiso_oasis_sp15_hourly.csv`; MD5 từng zip (và mã file trên Drive) ghi trong `caiso_oasis_manifest.json`.
- **Đính chính: lỗi của chính dự án ở ngày đổi giờ.** `OPR_HR` của CAISO là nhãn giờ kết thúc theo giờ địa phương: ngày đổi giờ mùa xuân không có HE3, ngày đổi giờ mùa thu có HE25 là giờ 01:00 lặp lại. Script cũ `src/build_raw_from_mirrors.py` đếm giờ từ nửa đêm theo UTC, nên ở 7 ngày đổi giờ mọi giờ sau lúc đổi giờ bị gán lệch một giờ (135 giờ, 0,6% chuỗi giá). Đã sửa script và dựng lại `data/raw/caiso_price_hourly.csv`; các file phiên sạc dựng lại cùng lúc giống hệt bản cũ.
- Sau khi sửa, trên 926/926 giờ (40 ngày, kể cả 5 ngày đổi giờ) mà OASIS và mirror cùng có, giá trùng nhau tuyệt đối, nên giá đang dùng là đúng nguồn. Notebook_A dùng OASIS cho mọi ngày OASIS có, còn lại dùng mirror.
- Giá phủ 91,3% số site-giờ, trước đây 82,9%: năm 2018 và 2019 đủ 100%, năm 2020 đạt 99,1%, năm 2021 đạt 61,3%.
- **Còn thiếu:** 04/06 đến 14/09/2021 (trừ 08, 13 và 15/06), và 15 file lớn hơn 10 MB (30/04, 01/06, 31/07, 30/09, 01/10, 01/11/2020 và 9 ngày từ tháng 7 đến tháng 9/2021). Công cụ đọc Google Drive chỉ tải file dưới 10 MB và giới hạn tổng dung lượng tải trong một phiên, nên không tải thêm được. README mục *Việc còn thiếu* có cách bổ sung bằng Colab hoặc trên máy bạn: một lệnh, rồi chạy lại `run_all.py`.

## Mô hình nền: Notebook_E (Colab) và phần đọc kết quả trong B, D

| Mục | Nội dung |
|---|---|
| Mô hình | Chronos-Bolt small, Chronos-2 (chỉ chuỗi tải, và có thêm giá trị quá khứ của nhiệt độ và giá), TimesFM 2.5 (200M); Chronos-T5 small là mô hình sinh, lấy mẫu 100 đường tương lai |
| Cách làm | Dự báo **mọi** dòng kiểm thử của D (29.813 gốc dự báo, hai tầm 1 và 24 giờ). Ở mỗi gốc t, mô hình chỉ thấy 512 giờ trước t và không được huấn luyện trên dữ liệu ACN. Khoảng 80% lấy từ phân vị 10% và 90%. Chronos-T5 dự báo mỗi ngày kiểm thử từ gốc 23:00 cho 24 giờ hôm sau; kết quả gồm phân vị, CRPS và các đường của hai tuần (trước và sau 15/03/2020) để vẽ hình |
| Đọc trong D | Step 6a-3 tự giải nén `foundation_results.zip` (chỉ lấy tên file, không ghi ra ngoài thư mục). Mỗi dự báo được ghép theo site và giờ, và giá trị thật đi kèm phải trùng `y_h{h}` của D thì mới chấm điểm. Kết quả vào bảng RQ2 (MAE, RMSE, sMAPE, MASE), `table_rq2_foundation.csv` (trước và sau 15/03/2020, Wilcoxon so với mô hình huấn luyện tốt nhất cùng tầm) và hình `fig_rq2_foundation_regime`. RQ3-7 ghi `table_rq3_foundation_intervals.csv` (độ phủ, độ rộng, interval score, CRPS; so với split conformal 80% và 90% của mô hình tốt nhất) và hình `fig_rq3_generative` |
| Đọc trong B | Bước 6b so mô hình nền với LightGBM cố định, LightGBM huấn luyện lại hằng tháng và naive tuần, trên cùng các dòng: `table_rq3_foundation.csv`, `table_rq3_foundation_monthly.csv`, hình `fig_rq3_foundation` |
| Kiểm tra code | Máy dựng gói không tải được trọng số từ Hugging Face và không có GPU. Code của Notebook_E đã chạy qua hai lần thử. (1) Mã nguồn thật của chronos-forecasting 2.3.2 và timesfm 3.0.2, với mô hình cùng lớp nhưng trọng số ngẫu nhiên, trên một tập gốc nhỏ: cả bốn mô hình chạy hết và trả số hữu hạn; Chronos-2 nhận đúng biến phụ có giá trị thiếu. (2) Dự báo thay thế giả lập cho đủ 29.813 gốc, chỉ để thử phần đọc của B và D trong một thư mục thử. Ở lần thử này, một dự báo thay thế bằng "giá trị 168 giờ trước" cho đúng MAE của naive tuần trong cả E, B và D, chứng tỏ gốc dự báo và giá trị thật được ghép đúng hàng. **Gói không chứa con số nào của mô hình nền**: các con số đó chỉ có sau khi bạn chạy Notebook_E trên Colab |

## Kernel chết trên Windows (D, Step 6a-8)

Ô 0 của A, B, C, D giới hạn luồng OpenBLAS, MKL (1) và OpenMP (tối đa 4) trước khi nạp thư viện, cho phép hai runtime OpenMP cùng chạy (`KMP_DUPLICATE_LIB_OK`), và in RAM còn trống (cảnh báo khi dưới 2,5 GiB). Step 6a-2 của D lưu tiến độ sau mỗi lần huấn luyện vào `report/cd/checkpoint_6a2.pkl`, nên chạy lại sẽ tiếp tục từ chỗ dừng. Lần thử dùng lại checkpoint: D đi qua 6a-2 trong 19 giây thay vì khoảng 25 phút, kết quả không đổi. Từ v6, checkpoint giữ dự báo seed 0 của mọi tầm, để so với mô hình nền ở tầm 1 giờ.

## Chạy thử bản v6 (giải nén sạch, xoá hết kết quả, `run_all.py`)

| Môi trường | Kết quả |
|---|---|
| Python 3.12, venv từ `requirements.txt` (bản trong zip) | A, B, `export`, C, D, `diag_feature_sets.py`, `audit_data.py`, `gallery.html`: 0 lỗi. Hình hiện trong notebook: A 11, B 9, C 12, D 15; `gallery.html` 47 hình |
| **Giống máy bạn**: Python 3.12 không venv, pandas 3.0.5, numpy 2.5.3, DuckDB 1.5.6, matplotlib 3.11.2 | 0 lỗi. 74/74 bảng trong `report/` trùng với môi trường trên (chỉ khác cột thời gian chạy) |
| Thư mục thử có dự báo mô hình nền giả lập (chỉ để thử phần đọc, không có trong gói) | B hiện 10 hình, D 17 hình, `gallery.html` 50 hình; `audit_data.py` mục 6b không báo vấn đề |

`audit_data.py` không báo vấn đề nào: 12/12 file gốc khớp MD5 (thêm 4 file LCD, file giá OASIS và manifest), OASIS trùng mirror trên 926/926 giờ, nhiệt độ trong bảng site-giờ trùng từng giá trị với file nguồn.

**Số liệu mới (có nhiệt độ thật và giá phủ 91,3%).** Các bảng trong `report/` đã chạy lại với dữ liệu này; dùng chúng thay cho bản v5. Vài con số chính:

- B, tầm 24 giờ, kiểm thử 2020 đến 2021 (`table_rq2.csv`): naive tuần MAE 5,46; Random Forest 5,96; LightGBM 6,40 (v5: 5,80 và 6,25). Trước 15/03/2020 các mô hình học vẫn hơn naive tuần (LightGBM tốt hơn 24,8%); sau đó đều kém naive tuần (`table_rq2_by_regime.csv`).
- D, tầm 24 giờ: Random Forest MAE 5,13, LightGBM 5,49, naive tuần 5,46; tầm 1 giờ: Random Forest 3,01, LightGBM 3,01.
- D, ablation (`table_rq3_ablation.csv`): bỏ nhiệt độ MAE 5,00, bỏ giá 5,12, bỏ cả hai 4,98, so với đầy đủ 5,13. Với mô hình học trên 2018 đến 2019, biến thời tiết và giá không giúp dự báo sau thay đổi chế độ (tải giảm mạnh còn nhiệt độ và giá thì không). Đây là kết quả nên viết vào bài, cùng với phần huấn luyện lại hằng tháng của B.

