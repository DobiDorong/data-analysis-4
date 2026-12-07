# =====================================================================
#  03 NumPy 센서 데이터와 이상 탐지 실습 8문제 -- 합치기 · nan · 표준화 · 3시그마 · IQR -- 정답
# =====================================================================
#  푸는 법)
#   1. 정답 파일입니다. 저장소 폴더에서 돌려 문제 파일의 칸과 비교합니다.
#        맥      python3 실습/정답/03_NumPy_센서데이터와_이상탐지_정답.py
#        윈도우  python 실습\정답\03_NumPy_센서데이터와_이상탐지_정답.py
#   2. 「이렇게 나오면 맞습니다」 칸과 숫자가 같으면 맞습니다(칸 맞춤은 참고).
#      값 앞에 붙은 머리말(table:, 길이: 같은 글자)과 칸 맞춤은 참고로 화면을 보고 따라 써 보세요. 채점은 숫자로 합니다.
#   3. 변수 이름은 직접 지으세요. ★ 는 돌리기 전에 답부터 적어 보라는 뜻입니다.
#   4. 쓰는 도구 줄에 함수 모양을 적어 뒀습니다. 외우지 말고 보고 쓰세요.
#      더 막히면 힌트에 적힌 교안 파일의 [섹션 번호]를 열어 같은 모양을 찾으세요.
#  01·02·03 교안에서 배운 도구만 씁니다. import numpy as np 도 이미 써 뒀습니다.
#  파일을 읽어 둔 변수가 미리 적혀 있는 문제도 있고, 그 읽는 줄을 직접 쓰는 문제도 있습니다.
# =====================================================================

import os
import numpy as np

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 줄들은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 파일은 "16_welding.csv" 처럼 이름만으로 읽습니다.

# =====================================================================
# [03-1] (1/8) 따로 읽은 센서를 한 덩어리로 합치기
# =====================================================================
volt = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, usecols=0, encoding="utf-8-sig")
cur = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, usecols=1, encoding="utf-8-sig")
press = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, usecols=4, encoding="utf-8-sig")
table = np.column_stack([volt, cur, press])
print("table:", table.shape, table.ndim, table.size)
labels = ["용접전압", "용접전류", "가압력"]
means = table.mean(axis=0)
for i in range(3):
    print(f"{labels[i]:<6} 평균 {means[i]:>9.2f}")
stacked = np.vstack([volt, cur, press])
print("vstack:", stacked.shape, "/ axis=0 평균 개수:", stacked.mean(axis=0).shape)
print("전치하면 같은가:", np.array_equal(stacked.T, table))
# 해설: column_stack 은 배열 하나를 "열" 하나로 세우므로 (162, 3) 입니다. 센서가 칸이 되어야 mean(axis=0) 이 센서별 평균이 됩니다.
#       vstack 은 센서가 "줄"이 되어 (3, 162) 가 되고, axis=0 평균은 시점마다 센서 3개를 섞은 의미 없는 값 162개가 됩니다. 오류가 안 나서 더 위험합니다.
#       자주 하는 실수: np.column_stack(volt, cur) 처럼 대괄호로 묶지 않으면 오류입니다. np.column_stack([volt, cur]) 로 씁니다.
print()


# =====================================================================
# [03-2] (2/8) 길이가 안 맞으면 -- 터지는 것과 조용히 지나가는 것
# =====================================================================
volt = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, usecols=0, encoding="utf-8-sig")
cur = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, usecols=1, encoding="utf-8-sig")
press = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, usecols=4, encoding="utf-8-sig")
short = press[:161]
print("길이:", volt.size, short.size)
try:
    np.column_stack([volt, short])
except ValueError as e:
    print("column_stack:", type(e).__name__)
try:
    np.vstack([volt, short])
except ValueError as e:
    print("vstack:", type(e).__name__)
print("hstack:", np.hstack([volt, short]).shape, "<- 오류 없이 한 줄로 이어 붙음")
# 해설: column_stack 과 vstack 은 길이가 같아야 해서 ValueError 가 납니다. 이건 오히려 좋은 신호입니다.
#       hstack 은 1차원끼리 이어 붙여 길이 323 인 한 줄 배열을 만들 뿐 센서를 합친 게 아닙니다. 오류가 안 나므로 shape 를 꼭 확인합니다.
#       자주 하는 실수: 합친 뒤 shape 를 안 보고 바로 mean 을 내면 틀린 결과가 그럴듯하게 나옵니다. 합치기 전에 .size 로 길이를 맞춰 보세요.
print()


# =====================================================================
# [03-3] (3/8) 빈 칸이 있는 파일 -- loadtxt 는 멈추고 genfromtxt 는 nan
# =====================================================================
names = ["sensor_02", "sensor_03", "sensor_04", "sensor_05", "sensor_06"]
try:
    np.loadtxt("19_열처리_공정.csv", delimiter=",", skiprows=1, usecols=(2, 3, 4, 5, 6), encoding="utf-8-sig")
except ValueError as e:
    print("loadtxt:", type(e).__name__, "-", e)
data = np.genfromtxt("19_열처리_공정.csv", delimiter=",", skip_header=1, usecols=(2, 3, 4, 5, 6), encoding="utf-8-sig")
print("shape:", data.shape)
print("nan 총 개수:", np.isnan(data).sum(), "/ 열별:", np.isnan(data).sum(axis=0))
counts = np.isnan(data).sum(axis=0)
worst = ""
most = -1
for i in range(5):
    print(f"{names[i]:<10} {counts[i]:>4}개")
    if counts[i] > most:
        most = counts[i]
        worst = names[i]
print("가장 많은 열:", worst)
# 해설: loadtxt 는 빈 칸을 숫자로 못 바꿔 ValueError 로 멈춥니다. genfromtxt 는 빈 칸을 nan 으로 채워 계속 읽습니다.
#       skiprows 와 skip_header 이름이 다릅니다. 둘 다 "첫 줄 건너뛰기" 인데 함수마다 이름이 달라 틀리면 TypeError 가 납니다.
#       자주 하는 실수: nan 이 있어도 읽기는 오류 없이 성공합니다. 읽은 직후 np.isnan(data).sum(axis=0) 으로 세어 보는 습관이 필요합니다.
print()


# =====================================================================
# [03-4] (4/8) nan 이 섞인 열의 함정 -- 평균이 nan, == 로는 못 찾음
# =====================================================================
data = np.genfromtxt("19_열처리_공정.csv", delimiter=",", skip_header=1, usecols=(2, 3, 4, 5, 6), encoding="utf-8-sig")
names = ["sensor_02", "sensor_03", "sensor_04", "sensor_05", "sensor_06"]
s2 = data[:, 0]
print("mean:", s2.mean(), "/ max:", s2.max())
print("== np.nan:", (s2 == np.nan).sum(), "/ np.isnan:", np.isnan(s2).sum())
print(f"nanmean {np.nanmean(s2):.4f} / nanstd {np.nanstd(s2):.4f} / nanmin {np.nanmin(s2):.2f} / nanmax {np.nanmax(s2):.2f}")
alive = (~np.isnan(s2)).sum()
print(f"alive {alive} / nansum/alive {np.nansum(s2) / alive:.4f} / nansum/전체 {np.nansum(s2) / s2.size:.4f}")
print("nanmean 과 같은 것은 nansum/alive 입니다")
# 해설: nan 이 하나라도 있으면 mean·max·sum·std 가 전부 nan 이 되지만 오류는 안 납니다. nan 은 계산하면 nan 입니다.
#       nan == nan 은 False 라서 == np.nan 으로는 하나도 못 찾습니다(0개). 반드시 np.isnan 을 씁니다.
#       자주 하는 실수: nansum 을 전체 개수로 나누면 빈 칸을 0 으로 친 것과 같아 평균이 낮게 나옵니다.
#       빈 칸을 0 으로 쳐서 포함하는 건 그 칸의 진짜 값이 0 이라고 현장에서 확인됐을 때만입니다. 모르면 nanmean(성한 개수로 나누기)을 씁니다.
print()


# =====================================================================
# [03-5] (5/8) nan 을 평균으로 채우고 전후 비교하기
# =====================================================================
data = np.genfromtxt("19_열처리_공정.csv", delimiter=",", skip_header=1, usecols=(2, 3, 4, 5, 6), encoding="utf-8-sig")
names = ["sensor_02", "sensor_03", "sensor_04", "sensor_05", "sensor_06"]
s3 = data[:, 1]
print(f"채우기 전: nan {np.isnan(s3).sum()}개 / nanmean {np.nanmean(s3):.4f} / nanstd {np.nanstd(s3):.4f}")
filled = np.where(np.isnan(s3), np.nanmean(s3), s3)
print(f"채운 뒤: nan {np.isnan(filled).sum()}개 / mean {filled.mean():.4f} / std {filled.std():.4f}")
print("원본 s3 의 nan:", np.isnan(s3).sum(), "개 (그대로)")
s3[np.isnan(s3)] = np.nanmean(s3)
print("직접 채운 뒤 s3 nan:", np.isnan(s3).sum(), "개 / data 두 번째 열 nan:", np.isnan(data[:, 1]).sum(), "개")
# 해설: 평균으로 채우면 평균은 그대로인데 표준편차는 작아집니다(채운 값이 전부 평균이라 흩어짐이 줄어듭니다). 분석이 실제보다 깨끗해 보일 수 있다는 뜻입니다.
#       np.where 는 새 배열을 돌려줘서 원본이 그대로이고, 배열[조건] = 값 은 원본을 바꿉니다. s3 = data[:, 1] 은 data 와 같은 칸을 보는 "뷰"(새 복사본이 아님)라 s3 를 바꾸면 data 도 바뀝니다.
#       자주 하는 실수: 채울지 말지, 무엇으로 채울지는 상황이 정합니다. 센서가 못 보낸 건지 값이 0 이라 안 적힌 건지는 현장에 확인해야 합니다.
print()


# =====================================================================
# [03-6] (6/8) 서로 다른 자를 맞추기 -- 정규화 · 표준화 · clip
# =====================================================================
s2 = np.loadtxt("20_cmapss_fd001_sample.csv", delimiter=",", skiprows=1, usecols=6, encoding="utf-8-sig")
s9 = np.loadtxt("20_cmapss_fd001_sample.csv", delimiter=",", skiprows=1, usecols=13, encoding="utf-8-sig")
print(f"s_2 범위 {s2.min():.2f} ~ {s2.max():.2f} / s_9 범위 {s9.min():.2f} ~ {s9.max():.2f}")
n2 = (s2 - s2.min()) / (s2.max() - s2.min())
n9 = (s9 - s9.min()) / (s9.max() - s9.min())
print("정규화 s_2:", n2.min(), n2.max(), "/ s_9:", n9.min(), n9.max())
z2 = (s2 - s2.mean()) / s2.std()
z9 = (s9 - s9.mean()) / s9.std()
print(f"표준화 표준편차 s_2 {z2.std():.2f} / s_9 {z9.std():.2f}")
new = (9100 - s9.min()) / (s9.max() - s9.min())
print(f"새 값 정규화 {new:.4f} / clip 후 {np.clip(new, 0, 1):.4f}")
# 해설: 두 센서는 값 크기가 약 14배(평균 641.76 대 9061.22), 변하는 범위가 약 22배(2.77 대 61.82) 달라서 그대로는 비교가 안 됩니다. 정규화·표준화로 같은 자에 올려야 같이 볼 수 있습니다.
#       정규화는 지금까지의 최소·최대에 묶여 있어서 새 값이 범위를 벗어나면 1 을 넘습니다. clip 은 억지로 묶는 것이고 어떻게 처리할지는 현장이 정합니다.
#       자주 하는 실수: 정규화 식에서 (배열.max() - 배열.min()) 의 괄호를 빼면 계산 순서가 달라져 틀립니다. 표준화는 평균과 표준편차를 NumPy 기본(ddof=0)으로 썼습니다.
print()


# =====================================================================
# [03-7] (7/8) Z-score 로 이상 고르기 -- 임계값을 바꿔 가며
# =====================================================================
oil = np.genfromtxt("12_metro_compressor.csv", delimiter=",", skip_header=1, usecols=4, encoding="utf-8-sig")
print("nan 개수:", np.isnan(oil).sum())
zabs = np.abs(oil - np.nanmean(oil)) / np.nanstd(oil)
for t in (1.5, 2.0, 2.5, 3.0):
    print(f"|Z| > {t:.1f}  ->  {(zabs > t).sum()}개")
print("2.0 에서 잡힌 줄 번호(앞 5개):", np.where(zabs > 2.0)[0][:5])
print("nan 자리 |Z|:", zabs[np.isnan(oil)][:1])
# nan 은 > 2.0 같은 크기 비교에서 False 라서(!= 만 True) 잡힌 목록에서 조용히 빠집니다.
# 해설: 기준선을 올리면 건수는 줄어듭니다. 3 은 자연법칙이 아니라 관습이라 2 나 2.5 로 쓰는 현장도 있어, 여러 값으로 돌려 보고 건수가 어떻게 변하는지 봅니다.
#       nan 자리의 |Z| 도 nan 이고, nan 은 > 비교에서 False 라서 오류 없이 빠집니다. 빈 칸이 이상이었을 수도 있다는 점을 따로 확인해야 합니다.
#       자주 하는 실수: np.mean/np.std 를 쓰면 nan 이 퍼져서 전부 nan 이 됩니다. nan 이 있는 열에는 np.nanmean·np.nanstd 를 씁니다.
print()


# =====================================================================
# [03-8] (8/8) 종합 -- 이상치가 자기를 숨기는 장면과 IQR 검산
# =====================================================================
arr = np.genfromtxt("16_diecasting.csv", delimiter=",", skip_header=1, usecols=(0, 3, 6), encoding="utf-8-sig")
shot, ct, status = arr[:, 0], arr[:, 1], arr[:, 2]
print("사이클타임 nan:", np.isnan(ct).sum())
ok = ~np.isnan(ct)
shot, ct, status = shot[ok], ct[ok], status[ok]
print("남은 개수:", ct.size)
z0 = np.abs(ct - ct.mean()) / ct.std()
print("1차 3시그마:", shot[z0 > 3].astype(int))
mask = np.ones(ct.size, dtype=bool)
for turn in range(1, 6):
    m, s = ct[mask].mean(), ct[mask].std()
    far = np.abs(ct - m) / s > 3
    print(f"{turn}차: 성한 값 {mask.sum()}개 -> 3시그마 밖 {far.sum()}개 {shot[far].astype(int)}")
    if np.array_equal(~far, mask):
        break
    mask = ~far
q1, q3 = np.percentile(ct, [25, 75])
iqr = q3 - q1
far_iqr = (ct < q1 - 1.5 * iqr) | (ct > q3 + 1.5 * iqr)
print("마지막 차수와 IQR 이 같은가:", np.array_equal(far_iqr, far))
print("IQR 이상 중 상태 1:", (far_iqr & (status == 1)).sum(), "개 / 상태 1 전체:", (status == 1).sum(), "개")
# 해설: nan 은 먼저 걸러내야 평균·표준편차가 nan 이 안 됩니다. shot, ct, status 는 같은 ok 마스크로 걸러야 줄이 서로 어긋나지 않습니다.
#       극단값이 평균과 표준편차를 끌어올리면 3시그마가 다른 이상치를 못 잡습니다. 그래서 잡힌 값을 빼고 다시 재거나, 평균을 안 쓰는 IQR 로 검산합니다. 잡힌 값은 지우는 게 아니라 표시만 하는 것입니다.
#       자주 하는 실수: 반복할수록 표준편차가 줄어 정상 값까지 잡을 수 있으니 break 조건과 결과를 꼭 눈으로 확인하세요. 상태 1 이 정말 이상인지는 설명 문서가 없어 확인 못 했습니다.
print()
