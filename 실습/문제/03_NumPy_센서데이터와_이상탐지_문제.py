# =====================================================================
#  03 NumPy 센서 데이터와 이상 탐지 실습 8문제 -- 합치기 · nan · 표준화 · 3시그마 · IQR
# =====================================================================
#  푸는 법)
#   1. TODO 아래에 코드를 쓰고 저장한 뒤, 저장소 폴더에서 돌립니다.
#        맥      python3 실습/문제/03_NumPy_센서데이터와_이상탐지_문제.py
#        윈도우  python 실습\문제\03_NumPy_센서데이터와_이상탐지_문제.py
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
#  쓰는 도구 :
#    np.column_stack([a, b, c])   (1차원 여러 개를 열로 세워 2차원으로, 대괄호 한 번 더)
#    np.vstack([a, b])   (위아래로 쌓기)   ·   배열.T   (행열 맞바꾸기)
#    배열.mean(axis=0)   ·   np.array_equal(a, b)   (모양과 값이 전부 같은가)
#
#  용접 데이터에서 용접전압·용접전류·가압력을 센서별로 따로 읽어 둔 상태입니다.
#  하나의 표로 합쳐 열별 평균을 한 번에 구하고, 잘못 쌓으면 어떻게 되는지도 봅니다.
#
#  주어진 것)  volt, cur, press (16_welding.csv 에서 한 열씩 읽어 둔 1차원 배열 3개)
#  할 일)
#    1. 세 배열을 column_stack 으로 합쳐 table 에 담고 shape · ndim · size 를 머리말 'table:' 뒤에 한 줄로 출력하세요.
#    2. 열별 평균을 이름과 함께 세 줄로 출력하세요. (이름 리스트 ["용접전압", "용접전류", "가압력"] 와 for 사용, 소수 둘째)
#       칸 맞춤은 f-string 으로 이름 {이름:<6}, 평균 {값:>9.2f} 입니다(01 교안 f-string 메모).
#    3. 같은 세 배열을 vstack 으로 쌓은 stacked 의 shape 와, stacked.mean(axis=0) 의 개수(.shape)를 출력하세요.
#       머리말은 'vstack:' 과 '/ axis=0 평균 개수:' 입니다.
#    4. stacked.T 가 table 과 같은지 np.array_equal 로 머리말 '전치하면 같은가:' 뒤에 출력하세요.
#    -> 아래 화면처럼 6줄
#
#  ★ column_stack 의 shape 은 (162, 3) 일까요, (3, 162) 일까요? vstack 한 것의 열별 평균은 몇 개가 나올까요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [1], [1-1], [1-2], [2], [2-1] 참고
#
volt = np.loadtxt(
    "16_welding.csv", delimiter=",", skiprows=1, usecols=0, encoding="utf-8-sig"
)
cur = np.loadtxt(
    "16_welding.csv", delimiter=",", skiprows=1, usecols=1, encoding="utf-8-sig"
)
press = np.loadtxt(
    "16_welding.csv", delimiter=",", skiprows=1, usecols=4, encoding="utf-8-sig"
)

# TODO: 여기에 코드를 쓰세요
table = np.column_stack([volt, cur, press])
print(table.shape, table.ndim, table.size)
name = ["용접전압", "용접전류", "가압력"]
for i in range(len(name)):
    print(f"{name[i]} 평균 {table.mean(axis=0)[i]:.2f}")
stacked = np.vstack([volt, cur, press])
print(stacked.shape, (stacked.mean(axis=0)).shape)
print(np.array_equal(stacked.T, table))
# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    table: (162, 3) 2 486
#    용접전압   평균    308.08
#    용접전류   평균   8065.37
#    가압력    평균   8761.01
#    vstack: (3, 162) / axis=0 평균 개수: (162,)
#    전치하면 같은가: True
# ---------------------------------------------------------------------


# =====================================================================
# [03-2] (2/8) 길이가 안 맞으면 -- 터지는 것과 조용히 지나가는 것
# =====================================================================
#  쓰는 도구 :
#    try: ...  except ValueError as e: print(type(e).__name__)
#    press[:161]   (마지막 하나를 뺀 슬라이싱)
#    np.column_stack([a, b]) · np.vstack([a, b]) · np.hstack([a, b])   ·   배열.shape
#
#  가압력 센서가 마지막 사이클에 신호를 못 보내 161개만 기록됐다고 해 봅니다.
#  합치는 세 방법이 이 상황에서 각각 어떻게 반응하는지 확인합니다.
#
#  주어진 것)  volt, cur, press (162개씩), 그리고 short 는 아래에서 직접 만드는 161개 배열
#  할 일)
#    1. press 의 앞 161개를 short 에 담고 volt 와 short 의 길이를 머리말 '길이:' 뒤에 출력하세요.
#    2. column_stack([volt, short]) 를 try 로 감싸 오류 이름을 머리말 'column_stack:' 뒤에 출력하세요.
#    3. vstack([volt, short]) 도 같은 식으로 머리말 'vstack:' 뒤에 출력하세요.
#    4. hstack([volt, short]) 의 shape 를 머리말 'hstack:' 뒤에 출력하고, 같은 줄 끝에 오류가 났는지 안 났는지를 화면처럼 붙이세요.
#    -> 아래 화면처럼 4줄
#
#  ★ 세 가지 중 오류가 안 나는 건 어느 것일까요? 그 결과는 센서 두 개를 합친 것일까요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [3] 참고
#
volt = np.loadtxt(
    "16_welding.csv", delimiter=",", skiprows=1, usecols=0, encoding="utf-8-sig"
)
cur = np.loadtxt(
    "16_welding.csv", delimiter=",", skiprows=1, usecols=1, encoding="utf-8-sig"
)
press = np.loadtxt(
    "16_welding.csv", delimiter=",", skiprows=1, usecols=4, encoding="utf-8-sig"
)

# TODO: 여기에 코드를 쓰세요
short = press[:161]
print(len(volt), len(short))
try:
    np.column_stack([volt, short])
except Exception as e:
    print("column_stack:", type(e).__name__)
try:
    np.vstack([volt, short])
except Exception as e:
    print("vstack:", type(e).__name__)
try:
    np.hstack([volt, short])
    print(np.hstack([volt, short]).shape, "오류 없이 출력")
except Exception as e:
    print("hstack:", type(e).__name__)
# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    길이: 162 161
#    column_stack: ValueError
#    vstack: ValueError
#    hstack: (323,) <- 오류 없이 한 줄로 이어 붙음
# ---------------------------------------------------------------------


# =====================================================================
# [03-3] (3/8) 빈 칸이 있는 파일 -- loadtxt 는 멈추고 genfromtxt 는 nan
# =====================================================================
#  쓰는 도구 :
#    np.loadtxt(...)   빈 칸을 만나면 ValueError  ·  try: ... except ValueError as e: print(e)
#    np.genfromtxt("파일", delimiter=",", skip_header=1, usecols=(2, 3), encoding="utf-8-sig")   (빈 칸은 nan)
#    np.isnan(배열)   (칸마다 nan 이면 True)  ·  np.isnan(배열).sum()  ·  np.isnan(배열).sum(axis=0)
#
#  열처리 공정 센서 파일(19_열처리_공정.csv)에는 비어 있는 칸(결측)이 많습니다.
#  측정시각(번호 0) 은 글자라서 빼고, sensor_02~sensor_06 (번호 2~6) 다섯 열만 읽어 빈 칸을 셉니다.
#
#  주어진 것)  names (다섯 열 이름) 는 아래에 적어 뒀습니다. 파일 읽는 줄은 직접 쓰세요.
#  할 일)
#    1. loadtxt 로 같은 열들을 읽는 코드를 try 로 감싸 오류 이름과 메시지를 출력하세요. (usecols=(2, 3, 4, 5, 6), skiprows=1)
#    2. genfromtxt 로 다섯 열을 읽어 data 에 담고 shape 를 출력하세요.
#    3. nan 총 개수와 열별 nan 개수를 출력하세요.
#    4. 열별 nan 개수를 이름과 함께 한 줄씩 출력하고, 가장 많은 열 이름을 마지막 줄에 출력하세요. (for 와 if 로)
#       칸 맞춤은 이름 {이름:<10}, 개수 {개수:>4} 입니다(참고).
#    -> 아래 화면처럼 9줄
#
#  ★ loadtxt 는 어떤 오류를 낼까요? 다섯 열 중 빈 칸이 가장 많은 열은 몇 번째일 것 같나요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [4], [5-2] 참고 (그리고 02 파일 [7-3])
#
names = ["sensor_02", "sensor_03", "sensor_04", "sensor_05", "sensor_06"]

# TODO: 여기에 코드를 쓰세요
try:
    np.loadtxt(
        "19_열처리_공정.csv",
        delimiter=",",
        skiprows=1,
        usecols=(2, 3, 4, 5, 6),
        encoding="utf-8-sig",
    )
except Exception as e:
    print("loadtxt:", type(e).__name__, "-", e)
data = np.genfromtxt(
    "19_열처리_공정.csv",
    delimiter=",",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    encoding="utf-8-sig",
)
print("data shape:", data.shape)
print("nan 개수:", np.isnan(data).sum(), "열별 개수:", np.isnan(data).sum(axis=0))
t = 0
for i in range(len(names)):
    print(f"{names[i]} {np.isnan(data).sum(axis=0)[i]:>7}개")
    if np.isnan(data).sum(axis=0)[i] > t:
        t = np.isnan(data).sum(axis=0)[i]
        max_name = names[i]
print("가장 많은 열:", max_name)

# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    loadtxt: ValueError - could not convert string '' to float64 at row 0, column 4.
#    shape: (302, 5)
#    nan 총 개수: 247 / 열별: [  6  15  30  76 120]
#    sensor_02     6개
#    sensor_03    15개
#    sensor_04    30개
#    sensor_05    76개
#    sensor_06   120개
#    가장 많은 열: sensor_06
# ---------------------------------------------------------------------


# =====================================================================
# [03-4] (4/8) nan 이 섞인 열의 함정 -- 평균이 nan, == 로는 못 찾음
# =====================================================================
#  쓰는 도구 :
#    배열.mean() · 배열.max()   (nan 이 있으면 nan)   ·   (배열 == np.nan).sum()
#    np.isnan(배열).sum()   ·   (~np.isnan(배열)).sum()   (nan 이 아닌 개수)
#    np.nanmean(배열) · np.nanstd(배열) · np.nanmin(배열) · np.nanmax(배열) · np.nansum(배열)
#
#  sensor_02 (빈 칸 6개)의 평균을 구하려는데 nan 이 나옵니다. 왜 그런지 확인하고 제대로 재 봅니다.
#  nansum 을 "몇 개"로 나눠야 nanmean 과 같은지도 직접 확인합니다.
#
#  주어진 것)  data, names (미리 읽어 뒀습니다) · sensor_02 는 data 의 첫 열
#  할 일)
#    1. s2.mean() 과 s2.max() 를 머리말 'mean:' 과 '/ max:' 뒤에 한 줄로 출력하세요.
#    2. (s2 == np.nan).sum() 과 np.isnan(s2).sum() 을 머리말 '== np.nan:' 과 '/ np.isnan:' 뒤에 한 줄로 출력하세요.
#    3. nanmean · nanstd 는 소수 넷째, nanmin · nanmax 는 소수 둘째로 f-string 한 줄에 출력하세요. (머리말은 화면 그대로)
#    4. nan 이 아닌 개수 alive 를 구하고, nansum / alive 와 nansum / 전체 개수를 소수 넷째로 출력하세요. (머리말은 화면 그대로)
#    5. 둘 중 어느 쪽이 nanmean 과 같은지 화면처럼 한 문장으로 출력하세요.
#    -> 아래 화면처럼 5줄
#
#  ★ (s2 == np.nan).sum() 은 몇 일까요? nansum / 전체 개수 는 nanmean 보다 클까요, 작을까요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [5], [5-1], [5-2], [6], [6-1] 참고
#
data = np.genfromtxt(
    "19_열처리_공정.csv",
    delimiter=",",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    encoding="utf-8-sig",
)
names = ["sensor_02", "sensor_03", "sensor_04", "sensor_05", "sensor_06"]
s2 = data[:, 0]

# TODO: 여기에 코드를 쓰세요
print(s2.mean(), s2.max())
print((s2 == np.nan).sum(), np.isnan(s2).sum())
print(
    f"nanmean: {np.nanmean(s2):.2f} nanstd: {np.nanstd(s2):.2f} nanmin: {np.nanmin(s2)} nanmax: {np.nanmax(s2)}"
)
alive = (~np.isnan(s2)).sum()
print(
    f"{alive} alive: {np.nansum(s2)/alive:.4f} 전체 개수: {np.nansum(s2)/len(s2):.4f}"
)
print("nanmean 과 같은 것은 alive로 나눴을때")
# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    mean: nan / max: nan
#    == np.nan: 0 / np.isnan: 6
#    nanmean 282.9140 / nanstd 9.3591 / nanmin 268.80 / nanmax 296.33
#    alive 296 / nansum/alive 282.9140 / nansum/전체 277.2931
#    nanmean 과 같은 것은 nansum/alive 입니다
# ---------------------------------------------------------------------


# =====================================================================
# [03-5] (5/8) nan 을 평균으로 채우고 전후 비교하기
# =====================================================================
#  쓰는 도구 :
#    np.where(조건, 참일 때 값, 아닐 때 값)   (새 배열을 돌려줌 · 원본은 그대로)
#    배열[np.isnan(배열)] = 값   (True 인 칸에 대입 · 원본이 바뀜)
#    np.nanmean(배열) · np.nanstd(배열) · 배열.mean() · 배열.std()
#    data[:, 1]   (열 하나 꺼내기 · 이렇게 : 로 꺼낸 것은 새 복사본이 아니라 원본 data 와 같은 칸을 보는 '뷰' 입니다)
#
#  sensor_03 (빈 칸 15개)의 빈 칸을 그 열의 평균으로 채워 분석에 쓸 수 있게 만듭니다.
#  채운 뒤에 평균과 표준편차가 어떻게 달라지는지, 그리고 원본이 바뀌는 경우와 안 바뀌는 경우를 봅니다.
#
#  주어진 것)  data, names (미리 읽어 뒀습니다) · sensor_03 는 data 의 두 번째 열(번호 1)
#  할 일)
#    1. 채우기 전의 nan 개수, nanmean, nanstd 를 출력하세요. (소수 넷째)
#    2. np.where 로 nan 자리만 nanmean 으로 채운 새 배열 filled 를 만들고, filled 의 nan 개수 · mean · std 를 출력하세요. (소수 넷째)
#    3. 원본 s3 에는 nan 이 아직 몇 개 남아 있는지 출력하세요. (np.where 는 새 배열을 돌려줍니다)
#    4. 이번에는 s3[np.isnan(s3)] = np.nanmean(s3) 로 직접 채운 뒤, s3 와 data 의 두 번째 열(data[:, 1])의 nan 개수를 각각 출력하세요.
#    -> 아래 화면처럼 4줄
#
#  ★ 채운 뒤의 평균은 채우기 전과 같을까요, 달라질까요? 표준편차는 커질까요, 작아질까요? s3 를 채우면 data 도 바뀔까요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [6], 실습 ① 와 그 아래 filled·vib[np.isnan(vib)] 두 줄 참고
#
data = np.genfromtxt(
    "19_열처리_공정.csv",
    delimiter=",",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    encoding="utf-8-sig",
)
names = ["sensor_02", "sensor_03", "sensor_04", "sensor_05", "sensor_06"]
s3 = data[:, 1]

# TODO: 여기에 코드를 쓰세요
print(
    f"nan 개수: {np.isnan(s3).sum()}개 nanmean: {np.nanmean(s3):.4f} nanstd: {np.nanstd(s3):.4f}"
)
filled = np.where(np.isnan(s3), np.nanmean(s3), s3)
print(
    f"채운 후 nan 개수: {np.isnan(filled).sum()}개 mean: {filled.mean():.4f} std: {filled.std():.4f}"
)
print("원본의 nan개수:", np.isnan(s3).sum())
s3[np.isnan(s3)] = np.nanmean(s3)
print(
    f"s3의 nan 개수: {np.isnan(s3).sum()} data의 두 번째 열 nan개수: {np.isnan(data[:,1]).sum()}"
)
# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    채우기 전: nan 15개 / nanmean 329.7745 / nanstd 6.7721
#    채운 뒤: nan 0개 / mean 329.7745 / std 6.6018
#    원본 s3 의 nan: 15 개 (그대로)
#    직접 채운 뒤 s3 nan: 0 개 / data 두 번째 열 nan: 0 개
# ---------------------------------------------------------------------


# =====================================================================
# [03-6] (6/8) 서로 다른 자를 맞추기 -- 정규화 · 표준화 · clip
# =====================================================================
#  쓰는 도구 :
#    (배열 - 배열.min()) / (배열.max() - 배열.min())   (정규화, 0~1)
#    (배열 - 배열.mean()) / 배열.std()   (표준화)
#    np.clip(값, 최소, 최대)   (범위 밖은 끝값으로 자름)
#
#  20_cmapss_fd001_sample.csv 에서 s_2(번호 6)와 s_9(번호 13)은 값의 크기가 완전히 다릅니다.
#  두 센서를 같은 자로 맞춰 비교하고, 새 값이 들어왔을 때 정규화의 약점을 확인합니다.
#
#  주어진 것)  s2, s9 (미리 읽어 뒀습니다. 각 1116개)
#  할 일)
#    1. 두 센서의 최소 ~ 최대 범위를 소수 둘째로 출력하세요.
#    2. 두 센서를 각각 0~1 로 정규화해 n2, n9 에 담고 최소와 최대를 출력하세요.
#    3. 두 센서를 각각 표준화해 z2, z9 에 담고 표준편차를 소수 둘째로 출력하세요.
#    4. s9 에 9100 이라는 새 값이 들어왔다고 합시다. 지금까지의 최소·최대로 정규화한 값과, np.clip 으로 0~1 에 묶은 값을 소수 넷째로 출력하세요.
#    -> 아래 화면처럼 4줄
#
#  ★ 정규화한 두 센서의 최소와 최대는 각각 얼마일까요? 9100 은 s9 의 최대보다 큰 값입니다. 정규화하면 1 을 넘을까요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [7], [8-1], [8-1-1], [8-2] 참고
#
s2 = np.loadtxt(
    "20_cmapss_fd001_sample.csv",
    delimiter=",",
    skiprows=1,
    usecols=6,
    encoding="utf-8-sig",
)
s9 = np.loadtxt(
    "20_cmapss_fd001_sample.csv",
    delimiter=",",
    skiprows=1,
    usecols=13,
    encoding="utf-8-sig",
)

# TODO: 여기에 코드를 쓰세요
print(f"s2의 범위: {s2.min()}~{s2.max():.2f} / s9의 범위: {s9.min()}~{s9.max():.2f}")
n2 = (s2 - s2.min()) / (s2.max() - s2.min())
n9 = (s9 - s9.min()) / (s9.max() - s9.min())
print(f"n2 최대: {n2.max()} 최소: {n2.min()}\nn9 최대: {n9.max()} 최소: {n9.min()}")
z2 = (s2 - s2.mean()) / s2.std()
z9 = (s9 - s9.mean()) / s9.std()
print("z2 표준편차:", z2.std().round(2), " z9 표준편차:", z9.std().round(2))
print("9100 정규화:", ((9100 - s9.min()) / (s9.max() - s9.min())).round(4))
print(
    "9100 np.clip:", np.clip((9100 - s9.min()) / (s9.max() - s9.min()).round(4), 0, 1)
)

# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    s_2 범위 640.29 ~ 643.06 / s_9 범위 9029.66 ~ 9091.48
#    정규화 s_2: 0.0 1.0 / s_9: 0.0 1.0
#    표준화 표준편차 s_2 1.00 / s_9 1.00
#    새 값 정규화 1.1378 / clip 후 1.0000
# ---------------------------------------------------------------------


# =====================================================================
# [03-7] (7/8) Z-score 로 이상 고르기 -- 임계값을 바꿔 가며
# =====================================================================
#  쓰는 도구 :
#    np.abs(배열)   (절댓값)  ·  np.nanmean(배열) · np.nanstd(배열)   (nan 을 건너뛴 평균 · 표준편차)
#    Z-score 식은 교안 03 파일 [9] 머리 설명에 있습니다. nan 이 있는 열이라 어떤 평균·표준편차를 쓸지 골라 보세요
#    for t in (1.5, 2.0, 2.5, 3.0):   ·   (z > t).sum()   ·   np.where(z > t)[0]   (줄 번호)
#    f"{t:.1f}"  ·  배열[:개수]  (앞에서 개수만큼, 숫자만 바꿔 쓰세요)
#
#  공기압축기 오일온도(12_metro_compressor.csv 의 번호 4)에는 빈 칸이 하나 있습니다.
#  |Z| 기준선을 1.5 에서 3.0 까지 바꿔 가며 잡히는 줄 수가 어떻게 변하는지 봅니다. 3 시그마는 약속일 뿐입니다.
#
#  주어진 것)  파일 읽는 줄은 직접 쓰세요. 오일온도는 번호 4 열 하나뿐입니다.
#  할 일)
#    1. genfromtxt 로 오일온도 한 열을 읽어 oil 에 담고(skip_header=1, usecols=4) nan 개수를 출력하세요.
#    2. 알맞은 평균·표준편차로 |Z| 를 계산해 zabs 에 담으세요.
#    3. 기준선 1.5 · 2.0 · 2.5 · 3.0 마다 "|Z| > 기준  ->  N개" 를 출력하세요.
#    4. 기준선 2.0 에서 잡힌 줄 번호(앞 5개)를 np.where 로 출력하세요.
#    5. nan 이던 자리의 |Z| 값을 앞 1개만 출력하고, 왜 그 줄이 잡힌 목록에 안 들어가는지 한 줄 주석으로 적으세요.
#    -> 아래 화면처럼 7줄
#
#  ★ 기준선을 올리면 건수는 늘까요, 줄까요? 3.0 에서는 몇 건쯤 나올 것 같나요? nan 자리의 |Z| 는?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [4], [6], [9], [9-1] 참고
#

# TODO: 여기에 코드를 쓰세요
oil = np.genfromtxt(
    "12_metro_compressor.csv",
    delimiter=",",
    skip_header=1,
    usecols=4,
    encoding="utf-8-sig",
)
print("oil의 nan 개수:", np.isnan(oil).sum())
zabs = np.abs((oil - np.nanmean(oil)) / np.nanstd(oil))
for k in (1.5, 2.0, 2.5, 3.0):
    print(f"|Z| > {k} -> {(zabs>k).sum()}개")
print("2.0에서 잡힌 줄 번호", np.where(zabs > 2.0)[0].astype(int))
print("nan이던 자리의 |Z| 값:", zabs[np.isnan(oil)])
# nan은 어떤 비교에도 False를 반환하기 때문에 잡히지 않았다
# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    nan 개수: 1
#    |Z| > 1.5  ->  29개
#    |Z| > 2.0  ->  3개
#    |Z| > 2.5  ->  0개
#    |Z| > 3.0  ->  0개
#    2.0 에서 잡힌 줄 번호(앞 5개): [19 23 26]
#    nan 자리 |Z|: [nan]
# ---------------------------------------------------------------------


# =====================================================================
# [03-8] (8/8) 종합 -- 이상치가 자기를 숨기는 장면과 IQR 검산
# =====================================================================
#  쓰는 도구 :
#    배열[~np.isnan(배열)]   (nan 이 아닌 것만 남긴 새 배열)  ·  np.ones(개수, dtype=bool)   (전부 True 인 배열)
#    for turn in range(1, 6):   ·   np.array_equal(a, b)   ·   break   (결과가 더 안 바뀌면 멈춤)
#    np.percentile(배열, [25, 75])   (25%·75% 지점 값 두 개)   ·   IQR 경계는 교안 03 파일 [11-1] 메모
#    (조건1) & (조건2)   (둘 다)   ·   (조건1) | (조건2)   (하나라도)
#
#  주조 공정(16_diecasting.csv)의 사이클타임(번호 3)에는 빈 칸 14개와 아주 큰 값 몇 개가 있습니다.
#  큰 값이 평균과 표준편차를 끌어올려 다른 이상치를 숨기는지 3시그마를 반복해 보고, 평균을 안 쓰는 IQR 로 검산합니다.
#  상태(번호 6, 0/1 의 뜻은 설명 문서가 없어 확인 못 했습니다)와 겹치는 정도도 봅니다.
#
#  주어진 것)  파일 읽는 줄은 직접 쓰세요. 필요한 열은 샷(0) · 사이클타임(3) · 상태(6) 세 열입니다.
#  할 일)
#    1. genfromtxt 로 세 열(usecols=(0, 3, 6))을 읽어 shot, ct, status 로 나누고, 사이클타임의 nan 개수를 출력하세요.
#    2. nan 이 아닌 줄만 남겨 shot, ct, status 를 같은 조건으로 걸러 담고(x = ... [~np.isnan(ct)]) 남은 개수를 출력하세요.
#    3. 1차 3시그마(평균·표준편차 전체 사용)로 잡히는 샷 번호를 출력하세요.
#    4. 최대 5번 반복하세요. 매번 직전에 이상으로 잡힌 값은 빼고 평균·표준편차를 다시 구해 "N차: 성한 값 몇 개 -> 3시그마 밖 몇 개 [샷 번호]" 를 출력하고, 더 안 바뀌면 break 하세요.
#    5. 마지막 차수의 이상 샷과 IQR(1.5배) 방식의 이상 샷이 같은지 np.array_equal 로 출력하세요.
#    6. IQR 로 잡힌 샷 중 상태가 1 인 샷이 몇 개인지, 상태 1 인 샷은 모두 몇 개인지 출력하세요.
#    -> 아래 화면처럼 9줄
#
#  ★ 1차에서 3시그마로 몇 개가 잡힐까요? 반복할수록 잡히는 개수는 늘어날까요? IQR 결과와 같을까요?
# 내 예상:
#
#  ── 힌트 ── 교안 03 파일 [10], [10-1], [10-2], [10-3], [11-1] 참고
#

# TODO: 여기에 코드를 쓰세요
shot = np.genfromtxt(
    "16_diecasting.csv", delimiter=",", skip_header=1, usecols=0, encoding="utf-8-sig"
)
ct = np.genfromtxt(
    "16_diecasting.csv", delimiter=",", skip_header=1, usecols=3, encoding="utf-8-sig"
)
status = np.genfromtxt(
    "16_diecasting.csv", delimiter=",", skip_header=1, usecols=6, encoding="utf-8-sig"
)
print("사이클 타임 nan 개수:", np.isnan(ct).sum())
x = ~np.isnan(ct)
shot, ct, status = shot[x], ct[x], status[x]
print("남은 개수:", len(shot))
z = np.abs(ct - ct.mean()) / ct.std()
print("1차 3시그마:", shot[z > 3].astype(int))
mask = np.ones(ct.size, dtype=bool)
for i in range(1, 6):
    z = np.abs(ct - ct[mask].mean()) / ct[mask].std()
    print(
        f"{i}차: 성한 값: {mask.sum()}개 -> 3시그마 밖: {(z>3).sum()}개 {shot[z>3].astype(int)}"
    )
    if np.array_equal(mask, ~(z > 3)):
        break
    mask = ~(z > 3)
Q1 = np.quantile(ct, 0.25)
Q3 = np.quantile(ct, 0.75)
IQR = (Q3 - Q1) * 1.5
IQR_W = (ct < Q1 - IQR) | (ct > Q3 + IQR)
print("마지막 차수와 IQR 방식의 이상샷은 같은가:", np.array_equal(IQR_W, z > 3))
print(
    f"IQR로 잡힌 샷 중 상태가 1인 샷 개수: {status[IQR_W].sum().astype(int)} 상태 1인 샷 개수: {status.sum().astype(int)}"
)
# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    사이클타임 nan: 14
#    남은 개수: 188
#    1차 3시그마: [200]
#    1차: 성한 값 188개 -> 3시그마 밖 1개 [200]
#    2차: 성한 값 187개 -> 3시그마 밖 2개 [181 200]
#    3차: 성한 값 186개 -> 3시그마 밖 6개 [147 181 182 191 196 200]
#    4차: 성한 값 182개 -> 3시그마 밖 6개 [147 181 182 191 196 200]
#    마지막 차수와 IQR 이 같은가: True
#    IQR 이상 중 상태 1: 5 개 / 상태 1 전체: 17 개
# ---------------------------------------------------------------------
