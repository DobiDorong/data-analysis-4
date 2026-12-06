# 맨 아래 [복습 노트]에 이 파일의 개념·코드 정리가 있습니다.
import os
import time
import numpy as np


def dp(name):
    """
    실행 위치가 어디든 data 폴더를 찾아주는 작은 도우미 함수
    "data/17_열처리.csv" 지금 있는 폴더 아래의 data를 뜻함.
    그래서 터미널이 어느 폴더에 서 있느냐에 따라 같은 코드가 되기도 하고
    FileNotFoundError 가 나기도 합니다.
    폴더 배치 data-analysis-4/data 밑에 있음
    """

    here = os.path.dirname(os.path.abspath(__file__))
    for c in (
        os.path.join("data", name),
        os.path.join(here, "data", name),
        os.path.join(here, "..", "data", name),
    ):
        if os.path.exists(c):
            return c
    return os.path.join("data", name)


DIE = dp("11_diecasting_series.csv")
COOL = dp("11_hydraulic_cooler.csv")
OUT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "outputs", "03_NumPy_이상탐지"
)
OUT_SHOW = "outputs\03_NumPy_이상탐지"
# [초보 메모] os.makedirs(경로, exist_ok=True) = 폴더를 만드는 것(이미 있어도 오류 없이 넘어감)
#   - 중간 폴더가 없으면 한꺼번에 만들어 줍니다.
os.makedirs(OUT, exist_ok=True)

# ===============================================
# 0.오늘 쓰는 두 파일 - 열 이름이 한쪽은 한글, 한쪽은 영어
# ===============================================
# 분석을 시작하기 전에 파일의 첫 줄(열 이름)부터 봅니다.
# 헤더 = 표의 첫 줄
print("=" * 60)
print("[0] 오늘 쓰는 파일 두 개의 첫 줄")

head_die = open(DIE, encoding="utf-8").readline().strip()
head_cool = open(COOL, encoding="utf-8").readline().strip()
print("    다이캐스팅 열 이름:", head_die)
# [초보 메모] 글자.split(",") = 글자를 쉼표 기준으로 잘라 리스트로 만드는 것
#   - "a,b,c".split(",") 는 ['a', 'b', 'c'] 이고, 뒤의 [1:] 은 첫 칸을 뺀 나머지입니다.
print("    유압쿨러   열 이름:", head_cool.split(",")[1:])
print()
print("[0-1] 첫 칸을 repr 로 다시 - 눈에 안 보이는 글자가 있는지")
print("    다이캐스팅 첫 칸:", repr(head_die.split(",")[0]))
print("    유압쿨러   첫 칸:", repr(head_cool.split(",")[0]))

print()
print("[0-2] encoding='utf-8-sig' 로 읽으면")
head_fix = open(COOL, encoding="utf-8-sig").readline().strip()
print("    유압쿨러   첫 칸:", repr(head_fix.split(",")[0]))
print(
    "    글자 수 비교    :",
    len(head_cool.split(",")[0]),
    "->",
    len(head_fix.split(",")[0]),
)

# ====================================================
# 1. 센서를 따로 들면 변수가 네 개 - column_stack 으로 하나로
# ====================================================
# 02 단원에서는 파일 전체를 한 번에 읽어 (40,5)를 얻었습니다.
# 오늘은 일부러 반대로 시작합니다. 센서를 하나씩 따로 읽어 보겠습니다.
# 현장에서 실제로 이렇게 됩니다 - 센서마다 파일이 따로 오거나, 필요한 열만
# 하나씩 꺼내 쓰다가 변수가 다섯 개, 열 개로 늘어납니다.
#
tick = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=0, encoding="utf-8-sig")
ct = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=1, encoding="utf-8-sig")
cyl = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=2, encoding="utf-8-sig")
inj = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=3, encoding="utf-8-sig")
clamp = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=4, encoding="utf-8-sig")
# ★ 위 다섯 줄은 같은 파일을 ★다섯 번 읽습니다. 손잡이를 하나씩 보면 -
#   np.loadtxt(DIE, ...)   "이 파일을 숫자 표로 읽어 줘"
#   delimiter=","          칸을 나누는 글자는 쉼표
#   skiprows=1             첫 줄(열 이름)은 숫자가 아니니 건너뛰어라
#   usecols=0              ★0번 칸만 읽어라   <- 줄마다 이 숫자만 다릅니다
#   encoding="utf-8-sig"   한글로 읽고, 맨 앞에 BOM 이 있으면 떼라
#   ★ usecols 가 0·1·2·3·4 로 바뀌는 게 전부입니다. 그래서 변수가 다섯 개가 됐어요.
#     파일을 다섯 번 읽는 건 낭비지만, "따로 들면 이렇게 된다" 를 보여 주는 자리입니다.
print("    사이클타임 앞 3개:", ct[:3], "/ shape", ct.shape)
print("    실린더압력 앞 3개:", cyl[:3], "/ shape", cyl.shape)
print("    주조압력   앞 3개:", inj[:3], "/ shape", inj.shape)
print("    형체력     앞 3개:", clamp[:3], "/ shape", clamp.shape)
print("    변수 4개 · 전부 1차원 · 각각 ndim", ct.ndim)

# 이 네 개를 하나로 합칩니다.
# column_stack = 1차원 배열 여러 개를 칸(열)으로 세워
# 2차원 배열 하나로 만드는 함수입니다. column이 "열"이고 stack이 "쌓기" 이름 그대로
# 괄호가 두 겹인 걸 조심하세요 - np.column_stack([a,b,c])
# 대괄호로 한 번 묶어서 "이 목록을 합쳐" 라고 해줘야 함.

print()
print("[1-1] column_stack 으로 네 개를 한 덩어리로")
# [이럴 때 쓴다] 따로 든 센서(1차원 배열) 여러 개를 한 표로 묶어 열별로 계산하고 싶을 때 -> np.column_stack
# [초보 메모] np.column_stack([a, b]) = 1차원 배열 여러 개를 열로 세워 2차원 배열 하나로 합치는 것
#   - 배열들을 [ ] 로 한 번 묶어 넘깁니다. 결과 shape 는 (줄 수, 배열 개수)
#   - 흔한 실수: 배열마다 길이가 다르면 ValueError 가 납니다.
sensors = np.column_stack([ct, cyl, inj, clamp])
names = ["사이클타임", "실린더압력", "주조압력", "형체력"]
print("    shape:", sensors.shape, "/ ndim", sensors.ndim, "/ size", sensors.size)
print("    앞 3줄:")
print(sensors[:3])
print("    검산: 50 x 4 =", 50 * 4, "/ size", sensors.size)
# [이럴 때 쓴다] 두 배열이 모양·값까지 똑같은지 검산하고 싶을 때 -> np.array_equal (결과는 안 바꾸고 맞는지만 알려 줌)
print("    0번 열이 사이클타임과 같나:", np.array_equal(sensors[:, 0], ct))

# 합쳤으니 02단원의 axis 가 바로 쓸모가 생깁니다.
print()
print("[1-2] 덩어리가 되면 한 줄로 끝나는 일")
print("    열별 평균:", sensors.mean(axis=0))
print("    열별 최대:", sensors.max(axis=0))
# [초보 메모] "%-10s %9.2f" % (값1, 값2) = 글자 틀의 % 자리에 값을 차례로 끼워 넣는 옛 방식(% 서식)
#   - %-10s 글자 10칸 왼쪽 맞춤, %9.2f 9칸 오른쪽 맞춤+소수 둘째, %d 정수
#   - 흔한 실수: 값이 둘 이상이면 ( ) 로 묶어야 합니다.
for i in range(4):
    print(
        "      %-10s 평균 %9.2f / 최대 %7.1f"
        % (names[i], sensors[:, i].mean(), sensors[:, i].max())
    )

# =================================================
# 2. 쌓는 방향 세 가지 - column_stack vstack hstack
# =================================================
# 합치는 함수가 세 개 있습니다. 이름이 비슷해서 자주 헷갈립니다.
# 작은 배열로 먼저 눈에 익히고 센서로 갑니다.
# vstack = 위아래로 쌓기. 줄이 늘어납니다.
# hstack = 좌우로 이어 붙이기
# * 1차원 배열끼리 hstack 하면 2차원이 안 됩니다. 한줄로 길어져요.
# stack 하는 요소들의 크기가 같아야 실행 가능

print("=" * 60)
print("[2] 쌓는 방향이 세 가지")

a = np.array([1.0, 2.0, 3.0])
b = np.array([10.0, 20.0, 30.0])
print("    a:", a, "/ b:", b)
print("    np.column_stack([a, b]) -> shape", np.column_stack([a, b]).shape)
print(np.column_stack([a, b]))
# [이럴 때 쓴다] 같은 길이의 줄을 아래에 더 쌓을 때 -> np.vstack / 한 줄 뒤에 그대로 이어 붙일 때 -> np.hstack
# [초보 메모] np.vstack([a, b]) = 위아래로 쌓아 줄을 늘리는 것, np.hstack([a, b]) = 좌우로 이어 붙이는 것
#   - 1차원끼리 hstack 하면 2차원이 아니라 더 긴 1차원 한 줄이 됩니다.
print("    np.vstack([a, b])       -> shape", np.vstack([a, b]).shape)
print(np.vstack([a, b]))
print("    np.hstack([a, b])       -> shape", np.hstack([a, b]).shape)
print(np.hstack([a, b]))

print()
print("[2-1] 그래서 센서 네 개를 vstack 하면")
stacked = np.vstack([ct, cyl, inj, clamp])
print("    vstack  shape:", stacked.shape, "<- 센서가 '줄' 이 됐습니다")
print("    column_stack shape:", sensors.shape, "<- 센서가 '칸' 입니다")
print("    vstack 한 것의 열별 평균 개수:", stacked.mean(axis=0).shape)
print(
    "    앞 3개 값:", stacked.mean(axis=0)[:3]
)  # 센서가 줄인 상태에서 열별 평균은 아무 의미가 없는 평균값. 하지만 오류가 뜨지 않는다.
# [초보 메모] 배열.T = 행과 열을 맞바꾼 배열을 돌려주는 것(전치)
#   - 아래 stacked 는 (4, 50) 이라 .T 하면 (50, 4) 가 되어 sensors 와 같아집니다.
print("    옮겨 심기(.T) 로도 같아지나:", np.array_equal(stacked.T, sensors))

# ==========================================
# 3. 길이가 안 맞으면 터집니다.
# ==========================================
# 합치기는 "개수가 똑같을 때만" 됩니다. 센서 하나가 한 줄 덜 기록됐다고 해 봅시다.
# 현장에서 자주 있는 일입니다 - 어떤 센서가 마지막 사이클에 신호를 못 보냈거나,
# 파일을 자를 때 한 줄이 잘렸거나.

print("=" * 60)
print("[3] 길이가 안 맞으면")

short = cyl[:49]  # 실린더압력에서 마지막 한 개를 뺀 것
print("    ct 길이", ct.size, "/ short 길이", short.size)
try:
    np.column_stack([ct, short])
except ValueError as e:
    print("    column_stack:", type(e).__name__, "-", e)
try:
    np.vstack([ct, short])
except ValueError as e:
    print("    vstack      :", type(e).__name__, "-", e)
# [초보 메모] 오류가 안 났다고 맞은 게 아닙니다. hstack 은 길이가 달라도 조용히 (99,) 를 만듭니다
#   - 합친 직후 shape 를 찍는 건 결과를 바꾸지 않지만, "내가 원한 모양인가" 를 알려 주는 검산입니다
print(
    "    hstack      :", np.hstack([ct, short]).shape, "<- 이건 오류가 안 납니다"
)  # 한 줄로 이어붙이기 때문에 오류가 뜨지 않음.


# =============================================================
# 4. 빈칸이 있는 파일 - loadtxt는 멈추고 genfromtxt 는 nan을 넣습니다.
# =============================================================
# 02단원 7에서 "빈 칸이 있으면 이렇게 된다"를 말로만 했습니다.
# 오늘 그 파일이 있음. 유압쿨러에는 빈 칸이 6개 있습니다.

# 결측 = 값이 비어 있는 것. 센서가 신호를 못 보냈거나,
# 기록이 누락됐거나, 사람이 안 적었거나. 이유는 여러 가지입니다.
# 영어로는 미싱 벨류
#
# nan = Not a Number. "숫자가 아님" 이라는 뜻의 값입니다.
# nan -> 0이 아님, 빈 문자열도 아님, "여기 값이 없다"를 숫자 자리에 넣어 두는 표시.
# 소수 배열에만 들어갈 수 있습니다.
print("=" * 60)
print("[4] 빈 칸이 있는 파일을 읽으면")

try:
    np.loadtxt(COOL, delimiter=",", skiprows=1, encoding="utf-8-sig")
except ValueError as e:
    print("    loadtxt    :", type(e).__name__, "-", e)
# genfromtxt = loadtxt 의 형. 빈 칸을 만나면 멈추지 않고
#           그 자리에 nan 을 넣고 계속 읽습니다.
#           ★ 손잡이 이름이 다릅니다 - loadtxt 는 skiprows, genfromtxt 는 skip_header 입니다.
#             같은 일(첫 줄 건너뛰기)인데 이름이 달라요. 외우지 말고 틀리면 고치면 됩니다.
# [이럴 때 쓴다] 빈 칸이 섞인 숫자 파일을 멈추지 않고 읽고 싶을 때 -> np.genfromtxt (빈 칸이 없으면 loadtxt 로 충분)
cool = np.genfromtxt(COOL, delimiter=",", skip_header=1, encoding="utf-8-sig")
print("    genfromtxt : shape", cool.shape, "/ 읽기 성공")
cycle = cool[:, 0]
oil = cool[:, 1]
vib = cool[:, 2]
eff = cool[:, 3]
power = cool[:, 4]
status = cool[:, 5]
print("    vibration 앞 8개:", vib[:8])
# [이럴 때 쓴다] nan 이 몇 개·어디에 있는지 찾고 싶을 때 -> np.isnan (== np.nan 으로는 못 찾음, 5-1번)
# [초보 메모] np.isnan(배열) = 값마다 nan 인지 True/False 로 알려 주는 것
#   - np.isnan(cool).sum() 은 True 를 1 로 세서 nan '개수', .sum(axis=0) 은 열별 nan 개수입니다.
print("    nan 총 개수:", np.isnan(cool).sum())
print("    열별 nan 개수:", np.isnan(cool).sum(axis=0))


# =================================================
# 5. nan 함정 둘 - 평균이 nan 이 되고, == 로는 못 찻습니다.
# =================================================
# 결측이 6개 있다는 걸 알았습니다. 44개는 멀쩡한 값입니다.
# 그럼 평균을 내면 44개의 평균이 나올 것 같습니다. 그렇게 되는지 봅시다.
print("=" * 60)
print("[5] 함정 둘 - nan 이 섞인 배열")

print("    vib.mean() :", vib.mean())
print("    vib.max()  :", vib.max())
print("    vib.sum()  :", vib.sum())
print("    vib.std()  :", vib.std())
print("    오류는 안 났습니다. 프로그램이 멀쩡히 돌았어요.")

# 그럼 nan 을 찾아서 빼면 되겠습니다. 02단원 10번의 불리언 인덱싱을 써 봅니다.
print()
print("[5-1] 그럼 nan 을 찾아 빼면 되겠네 - == 로 찾아보기")
print("    (vib == np.nan).sum() :", (vib == np.nan).sum())
print("    np.nan == np.nan      :", np.nan == np.nan)
print("    np.nan != np.nan      :", np.nan != np.nan)

# isnan = "이거 nan 이야?"를 값마다 물어보는 함수.
# 결과는 True/False 배열입니다.
print()
print("[5-2] np.isnan 으로 찾기")
print("    np.isnan(vib).sum()   :", np.isnan(vib).sum())
print("    빈 칸이 난 시점       :", cycle[np.isnan(vib)].astype(int))


print()
print("[5-3] 조건으로 고를 때도 nan 은 조용히 빠집니다")
# [초보 메모] (조건).sum() = 조건이 참인 칸의 '개수', 배열[조건].sum() = 그 칸 '값들의 합'
#   - (vib < 0.6).sum() 은 40(개), vib[vib < 0.6].sum() 은 21.164(진동 값을 더한 것)
#   - 개수가 필요하면 괄호 조건에 바로 .sum(), 값의 합이 필요하면 대괄호로 먼저 꺼낸 뒤 .sum()
print("    (vib <  0.6).sum() :", (vib < 0.6).sum())
print("    (vib >= 0.6).sum() :", (vib >= 0.6).sum())
print("    두 개를 더하면     :", (vib < 0.6).sum() + (vib >= 0.6).sum(), "/ 전체 50")


# ==================================================
# 6. nanmean 으로 피하기 - 다만 몇 개로 나눈 평균인지 보세요.
# =================================================
# nan을 건너뛰고 재 주는 짝 함수들이 있습니다. 이름 앞에 nan을 붙이면 됩니다.
#
# nanmean = nan을 빼고 낸 평균
# nanstd = nan을 빼고 낸 표준편차
# nansum = nan을 빼고 낸 합. -> nan을 0처럼 취급합니다.

print("=" * 60)
print("[6] nan 을 건너뛰고 재는 함수들")

print("    vib.mean()        :", vib.mean())
# [이럴 때 쓴다] nan 이 섞인 배열로 평균·표준편차·합을 내고 싶을 때 -> np.nanmean · np.nanstd · np.nansum
# [초보 메모] 평균 세 가지 - 배열.mean() 은 nan 하나에 결과 nan / np.nanmean 은 nan 을 건너뜀 / Pandas 열.mean() 은 기본으로 건너뜀(04 파일)
#   - 그래서 "평균 내려면 nan 을 0 으로 채워야 한다" 는 틀립니다. 0 이 진짜 값처럼 더해져 0.5660 이 0.4981 로 내려갑니다(6-1번 '전체 50' 줄)
#   - 건너뛰기 = 성한 값만 더해 성한 개수(44)로 나누기. nanstd·nansum·nanmin·nanmax 도 같은 짝입니다
print("    np.nanmean(vib)   : %.4f" % np.nanmean(vib))
print("    np.nanstd(vib)    : %.4f" % np.nanstd(vib))
print("    np.nansum(vib)    : %.3f" % np.nansum(vib))
print("    np.nanmin/nanmax  : %.2f / %.2f" % (np.nanmin(vib), np.nanmax(vib)))

# nanmean 이 "몇 개로 나눈 평균" 인지 직접 확인합니다.
print()
print("[6-1] 몇 개로 나눈 평균인가")
alive = (~np.isnan(vib)).sum()  # ~ 는 "뒤집기". nan 이 아닌 것의 개수


print(
    "    성한 값의 개수      :", alive, "/ 전체", vib.size
)  # nan을 제거한 값을 사용할지 제거 안 한 값을 사용할지는 상황이 정한다.
print(
    "    nansum / 성한 개수  : %.4f" % (np.nansum(vib) / alive)
)  # 계측 오류로 값을 측정하지 못한 경우는 nan을 제거하고 써야하지만 진동이 0이어서 측정되지 않았을 경우는 nan을 포함해서 해야한다.
print("    nansum / 전체 50    : %.4f" % (np.nansum(vib) / 50))
print("    위 둘 중 nanmean 과 같은 것은 첫 번째입니다")

print()
print("[6-2] 열 전체를 한 번에 - axis 는 02단원 그대로")
print("    cool.mean(axis=0)      :", cool.mean(axis=0))
print("    np.nanmean(cool, axis=0):", np.nanmean(cool, axis=0))


# =====================================================================
# 실습 ① - 진동과 냉각효율을 묶고 결측을 세기
# =====================================================================
# [문제]
#   0번~6번에서 배운 것만 씁니다. 이상 탐지는 아직 안 합니다.
#     ① 유압쿨러의 vibration(2번 열)과 cooling_efficiency(3번 열)를
#        column_stack 으로 묶어 shape 와 ndim 을 찍으세요.
#     ② 묶은 배열의 ★열별 결측 개수를 세세요.
#     ③ 결측이 난 시점(cycle 값)을 찍으세요.
#     ④ 그냥 mean(axis=0) 과 np.nanmean(axis=0) 을 나란히 찍어 비교하세요.
#        표준편차도 np.nanstd 로 같이 찍으세요.
#     ⑤ 진동의 결측을 그 열의 nanmean 으로 채우고, 채운 뒤 평균과 표준편차가
#        채우기 전과 어떻게 다른지 보세요.

# [예상 결과]
#   ① shape (50, 2) / ndim 2
#   ② [6 0]          <- 진동에만 6개
#   ③ [ 6 13 20 27 34 41]
#   ④ 그냥 mean -> [ nan 44.7]  ·  nanmean -> 0.5660 / 44.7038
#   ⑤ 채운 뒤 평균 0.5660(같음) / 표준편차 0.1101(줄었음)

cool = np.genfromtxt(COOL, delimiter=",", skip_header=1, encoding="utf-8-sig")
vib = cool[:, 2]
eff = cool[:, 3]
data = np.column_stack([vib, eff])
print(data.shape, data.ndim)
print(np.isnan(data).sum(axis=0))
print(cool[:, 0][np.isnan(vib)].astype(int))
print(np.mean(data, axis=0))
print(np.nanmean(data, axis=0))
print(np.nanstd(data, axis=0))
filled = np.where(
    np.isnan(vib), np.nanmean(vib), vib
)  # np.where(조건, 조건이 성립할 때 변경값, 나머지는 어떻게 할지)
# [이럴 때 쓴다] 조건에 따라 값을 골라 새 배열을 만들 때(원본 유지) -> np.where / 원본의 그 칸을 직접 바꿀 때 -> 배열[조건] = 값
# [초보 메모] 배열[조건] = 값 = 조건이 참인 칸만 한꺼번에 그 값으로 덮어쓰는 것
#   - 원본 vib 가 직접 바뀝니다(바로 위 np.where 는 새 배열 filled 만 만들고 vib 는 그대로 둠)
#   - 흔한 실수: 이 줄 뒤의 vib 에는 nan 이 없어서, nan 이 있다고 가정한 코드는 결과가 달라집니다.
vib[np.isnan(vib)] = np.nanmean(vib)
print(np.mean(vib))
print(np.std(vib))


# ===========================================================
# 7. 센서마다 자가 다릅니다 - 그대로 비교하면 진동은 영원히 안 걸립니다.
# ===========================================================
# 유압쿨러에는 센서가 네 개 있습니다. 각각 어떤 범위의 값을 갖는지 먼저 봅니다.
# 재기 전에 크기부터 봅니다.
print("=" * 60)
print("[7] 센서마다 자가 다릅니다")

cols = [oil, vib, eff, power]
labels = ["oil_temperature", "vibration", "cooling_efficiency", "cooling_power"]
print("    센서별 범위와 평균")
for i in range(4):
    print(
        "      %-19s %7.2f ~ %7.2f   평균 %7.3f"
        % (labels[i], np.nanmin(cols[i]), np.nanmax(cols[i]), np.nanmean(cols[i]))
    )

print()
print("[7-1] '평균에서 2 이상 떨어지면 이상' 이라는 규칙을 그대로 적용하면")
for i in range(4):
    far = (np.abs(cols[i] - np.nanmean(cols[i])) > 2).sum()
    print("      %-19s 2 이상 떨어진 값 %2d 개" % (labels[i], far))

print()
print("[7-2] 그런데 실제로 고장난 시점은")
print("    status 가 1 인 시점:", cycle[status == 1].astype(int))
print("    그때 진동        :", vib[status == 1])
print("    평소 진동(앞 5개):", vib[:5])
print(
    "    평소의 몇 배인가 : %.2f 배" % (vib[status == 1].mean() / np.nanmean(vib[:45]))
)


# ===================================
# 8. 자를 통일하는 두 방법 - 정규화와 표준화
# ===================================
# 정규화 = 값을 0과 1 사이로 옮기는 것.
# 표준화 = 평균을 0, 표준편차를 1이 되게 옮기는 것.
# 표준편차 = 값들이 평균에서 평균적으로 얼마나 떨어져 있나를 하나의 숫자로 나타낸 것.
# 크면 흩어져 있고, 작으면 모여 있습니다.
print("=" * 60)
print("[8] 자를 통일하는 두 가지 방법")

print("[8-1] 정규화 - 가장 작은 값을 0, 가장 큰 값을 1 로")
scaled = (oil - oil.min()) / (oil.max() - oil.min())
# ★ 이 한 줄에 네 가지가 겹쳐 있습니다. ★안쪽부터 떼어 보세요 -
#   oil.min()                50개 중 가장 낮은 온도
#   oil.max() - oil.min()    가장 높은 온도와 가장 낮은 온도의 ★차이(자의 전체 길이)
#   oil - oil.min()          모든 값에서 최솟값을 뺍니다 -> 가장 낮은 값이 0 이 됩니다
#   (위) / (아래)             그걸 자의 전체 길이로 나눕니다 -> 가장 높은 값이 1 이 됩니다
#   ★ 가운데 두 줄이 02단원의 브로드캐스팅입니다. 값 하나(최솟값)를 50개 전부에서
print("    oil 원본 앞 5개  :", oil[:5])
print("    정규화 앞 5개    :", scaled[:5])
# [초보 메모] tuple(배열) = 배열의 값을 ( ) 묶음(튜플)으로 바꾸는 것
#   - % 서식에 값 여러 개를 넣으려면 튜플이어야 해서, 배열 앞 5개를 튜플로 바꿨습니다.
print("    소수점 4자리로   : %.4f %.4f %.4f %.4f %.4f" % tuple(scaled[:5]))
print("    정규화 뒤 4개    :", scaled[-4:])
print("    최솟값 / 최댓값  :", scaled.min(), "/", scaled.max())
print("    0.05 아래로 뭉친 개수:", (scaled[:45] < 0.05).sum(), "/ 앞 45개")
print()
print(
    "[8-1-1] 새 측정값이 들어오면 - 정규화의 약점"
)  # 새 값이 들어오면 1을 넘을 수도 있다
newval = 62.0
print("    새로 들어온 oil 값: %.1f (지금까지의 최대는 %.1f)" % (newval, oil.max()))
print(
    "    같은 자로 정규화  : %.4f  <- 1 을 넘었습니다"
    % ((newval - oil.min()) / (oil.max() - oil.min()))
)
# [이럴 때 쓴다] 값이 정해진 범위(예: 0~1)를 넘지 않게 묶고 싶을 때 -> np.clip
# [초보 메모] np.clip(값, 최소, 최대) = 범위를 벗어난 값을 경계 값으로 잘라 맞추는 것
#   - np.clip(1.2, 0, 1) 은 1.0, np.clip(-0.3, 0, 1) 은 0.0
print(
    "    np.clip 으로 묶으면: %.4f"
    % np.clip(
        (newval - oil.min()) / (oil.max() - oil.min()), 0, 1
    )  # 새로운 값을 기존 기준으로 판단해서 생기는 오류. np.clip으로 억지로 묶을 수는 있지만 어떻게 할지는 현장에서 결정
)

print()
print("[8-2] 표준화 - 평균을 0, 표준편차를 1 로")
zoil = (oil - oil.mean()) / oil.std()
print("    oil 평균 %.4f / 표준편차 %.4f" % (oil.mean(), oil.std()))
print("    표준화 앞 5개    :", zoil[:5])
print("    표준화 뒤 4개    :", zoil[-4:])
print("    표준화한 것의 평균 / 표준편차: %.10f / %.10f" % (zoil.mean(), zoil.std()))

print()
print("[8-3] 네 센서를 전부 표준화해서 같이 놓으면")
zvib = (vib - np.nanmean(vib)) / np.nanstd(vib)
zeff = (eff - eff.mean()) / eff.std()
zpow = (power - power.mean()) / power.std()
print("    시점 47~50 의 표준화 값")
print("      oil :", zoil[-4:])
print("      vib :", zvib[-4:])
print("      eff :", zeff[-4:])
print("      pow :", zpow[-4:])
print("    7-1 에서 0 개였던 진동이 여기서는 3 을 넘습니다")


# ====================================
# Z-score로 이상 고르기 - 3시그마 규칙
# ====================================
# 8번에서 만든 표준화 값(Z-score)에 기준선 하나를 그으면 이상 탐지가 됩니다.
# Z-score = (값 - 평균) / 표준편차.
# "이 값이 평균에서 표준편차 몇 개만큼 떨어져 있나"를 나타내는 숫자입니다.
# z가 2면 "평균 표준편차 2개만큼 위" 라는 뜻.
#
# 시그마 = 표준편차를 가리키는 그리스 글자의 이름
# "3시그마" = "표준편차 3개만큼" 이라는 뜻이고, Z가 3이라는 말과 같습니다.
# 현장에서는 쓰리 시그마 라고 영어로 말하는 사람이 더 많습니다.
#
# 3시그마 규칙 =  "|Z| 가 3을 넘으면 이상으로 본다"는 널리 쓰는 관습입니다.
# 왜 3인가? = 값이 좌우 대칭인 산 모양으로 흩어져 있을 때 |Z| > 3 인 값은
# 전체의 0.3% 정도밖에 안나옵니다. 그래서 "천 개 중 셋 꼴로 드물다"를
# 기준으로 삼은 것.

# -중요- 3은 약속입니다. 자연법칙이 아니예요. 2로 하는 현장도 4로 하는 현장도 있습니다.
# "좌우 대칭인 산 모양"
print("=" * 60)
print("[9] Z-score 로 이상을 고르기")


zabs = np.abs(zoil)  # 절댓값. 위로 튄 것과 아래로 튄 것을 같이 보려고
print("    oil 의 |Z| 앞 5개:", zabs[:5])
# [이럴 때 쓴다] 가장 큰 값이 '언제(몇 번째)' 나왔는지 알고 싶을 때 -> argmax (값 자체는 max)
# [초보 메모] 배열.argmax() = 가장 큰 값이 '몇 번째 자리'에 있는지 알려 주는 것
#   - max 는 값을, argmax 는 자리 번호를 줍니다. 가장 작은 값의 자리는 argmin
print("    |Z| 가 가장 큰 값: %.4f / 그 시점 %d" % (zabs.max(), cycle[zabs.argmax()]))
print("    3 시그마 밖 개수 :", (zabs > 3).sum(), "/ 시점", cycle[zabs > 3].astype(int))
print(
    "    2 시그마 밖 개수 :", (zabs > 2).sum(), "/ 시점", cycle[zabs > 2].astype(int)
)  # z가 2,3이나 이상치 개수가 같다면 이쁜 데이터여서 선긋기가 편함. 운이 좋은 경우. 현업에선 거의 없는 상황

# argmax = "가장 큰 값이 몇 번째에 있나"를 알려주는 함수
# max는 값을 주고 argmax는 자리를 줍니다. 짝으로 외우세요.
# argmin은 가장 작은 값의 자리.

print()
print("[9-1] 같은 일을 진동으로 (nan 이 섞인 열)")
zvabs = np.abs(zvib)
print(
    "    3 시그마 밖 개수 :", (zvabs > 3).sum(), "/ 시점", cycle[zvabs > 3].astype(int)
)
print(
    "    2 시그마 밖 개수 :", (zvabs > 2).sum(), "/ 시점", cycle[zvabs > 2].astype(int)
)
print("    nan 자리의 |Z|   :", zvabs[np.isnan(vib)][:3])
# 왜 nan 자리의 |Z|가 nan인가 - Z-score는 (값 - 평균)/표준편차
# 값이 nan이니 뻴셈도 나눗셈도 nan이 됩니다.
# 그리고 nan은 어떤 비교에도 False를 줍니다. 그래서 >3으로 세면 조용히 빠짐.


print("    nan 은 > 3 비교에서 False 가 되어 조용히 빠집니다")


# =========================================
# 10. 이상치가 자기를 숨기는 장면
# =========================================
# 9번은 운이 좋았습니다. 이번에는 다이캐스팅 사이클타임으로 같은 일을 해 봅니다.
# 숫자를 먼저 눈으로보고, 분석 전에 눈으로 보는 건 언제나 남는 장사입니다.

print("=" * 60)
print("[10] 이상치가 자기를 숨기는 장면")

print("    사이클타임 50개를 눈으로 보기")
print("      1~10 번 :", ct[:10])
print("      41~50번 :", ct[40:])
print("    눈으로 수상한 것: 시점 43 · 46 · 48 · 50")

print()
print("[10-1] 1차 - 50개 전부로 평균과 표준편차를 재서 3시그마")
# [초보 메모] a, b = 값1, 값2 = 값 두 개를 변수 두 개에 한 번에 담는 것(언패킹)
#   - 여기서는 평균을 mean0 에, 표준편차를 sd0 에 담습니다.
mean0, sd0 = ct.mean(), ct.std()
z0 = np.abs(ct - mean0) / sd0
print(
    "    평균 %.2f / 표준편차 %.2f" % (mean0, sd0)
)  # 극단적인 이상치로 인해 표준편차가 한쪽으로 심하게 치우쳐져서 다른 이상치들이 걸러지지 않음.
print("    중앙값 %.2f  <- 평균과 이만큼 다릅니다" % np.median(ct))
print("    3시그마 밖:", (z0 > 3).sum(), "개 / 시점", tick[z0 > 3].astype(int))
print("    2시그마 밖:", (z0 > 2).sum(), "개 / 시점", tick[z0 > 2].astype(int))
print("    임계값을 2 로 낮춰도 개수가 그대로입니다")

print()
print("[10-2] 2차 - 1차에서 잡힌 것을 빼고 다시 재기")
keep = z0 <= 3
mean1, sd1 = ct[keep].mean(), ct[keep].std()
z1 = np.abs(ct - mean1) / sd1
print("    남은 개수 %d / 평균 %.2f / 표준편차 %.2f" % (keep.sum(), mean1, sd1))
print("    3시그마 밖:", (z1 > 3).sum(), "개 / 시점", tick[z1 > 3].astype(int))

print()
print("[10-3] 멈출 때까지 반복")
# [초보 메모] np.ones(개수, dtype=bool) = 전부 True 인 참/거짓 배열을 만드는 것
#   - mask 는 '남길 값은 True, 뺄 값은 False'로 표시해 두는 배열이고, ct[mask] 로 남은 값만 꺼냅니다.
mask = np.ones(ct.size, dtype=bool)


for turn in range(
    1, 6
):  # 반복을 할수록 표준편차가 작아지고 기준이 예민해진다. 정상값들도 걸러버릴 수 있음.
    m, s = ct[mask].mean(), ct[mask].std()
    far = np.abs(ct - m) / s > 3
    print(
        "    %d차: 성한 값 %2d개 / 평균 %8.2f / 표준편차 %8.2f -> 3시그마 밖 %d개 %s"
        % (turn, mask.sum(), m, s, far.sum(), tick[far].astype(int))
    )
    # [초보 메모] break = 반복(for)을 그 자리에서 바로 끝내는 것
    #   - 결과가 안 바뀌면 더 돌 필요가 없어 빠져나옵니다. 없으면 range(1, 6) 의 5번을 끝까지 돕니다.
    if np.array_equal(~far, mask):
        print("    %d차에서 결과가 안 바뀝니다. 여기서 멈춥니다." % turn)
        break
    mask = ~far
# 데이터가 이렇게 구성되어 있어서 자동으로 반복문이 멈춘 것이지 끝까지 반복될 수도 있다.
# 이상치로 걸린 값들을 버리는 것은 아니다. 분석자는 특정값이 이상치라고 표시하는 역할이지 지우는 역할은 아님. 실제 측정된 값일 수도 있음.


# ===========================================
# 11. 임계값을 바꿔 보기 사분위수라는 다른 자로 검산
# ===========================================
# 10번에서 "임계값을 2 로 낮춰도 그대로"를 봤습니다. 끝까지 내려 봅니다.

print("=" * 60)
print("[11] 임계값을 바꿔 보기 · 그리고 다른 자로 검산")

print("    1차 평균·표준편차로 임계값만 바꾸면")
for t in (1.0, 1.5, 2.0, 2.5, 3.0):
    print(
        "      |Z| > %.1f  ->  %2d 개  %s"
        % (t, (z0 > t).sum(), tick[z0 > t].astype(int))
    )

print()
print("    마지막 차수 평균·표준편차로 같은 임계값을 쓰면")
mf, sf = ct[mask].mean(), ct[mask].std()
zf = np.abs(ct - mf) / sf
for t in (1.0, 1.5, 2.0, 2.5, 3.0):
    print(
        "      |Z| > %.1f  ->  %2d 개  %s"
        % (t, (zf > t).sum(), tick[zf > t].astype(int))
    )


print()
print("[11-1] 사분위수로 한 번에 - 평균을 안 쓰는 자")
# [이럴 때 쓴다] 큰 이상치에 평균·표준편차가 끌려갈 때, 평균을 안 쓰는 자로 검산하고 싶을 때 -> np.percentile 로 IQR
# [초보 메모] np.percentile(배열, [25, 75]) = 줄 세웠을 때 25%·75% 지점의 값(사분위수)을 구하는 것
#   - 값 두 개가 돌아와 q1(1사분위), q3(3사분위)에 나눠 담깁니다.
# [초보 메모] IQR(사분위 범위) = q3 - q1, 가운데 절반의 값이 퍼진 폭을 재는 것
#   - q1 - 1.5*IQR 아래, q3 + 1.5*IQR 위를 이상으로 봅니다. 평균을 쓰지 않는 자입니다.
q1, q3 = np.percentile(ct, [25, 75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr

print("    1사분위 %.2f / 3사분위 %.2f / IQR %.2f" % (q1, q3, iqr))
print("    바깥 경계: %.2f 아래 또는 %.2f 위" % (low, high))
far_iqr = (ct < low) | (ct > high)
print("    바깥 개수:", far_iqr.sum(), "개 / 시점", tick[far_iqr].astype(int))
print(
    "    10-3 의 마지막 차수와 같은 답인가:",
    np.array_equal(tick[far_iqr], tick[zf > 3]),
)


# 여기서부터는 교재로 공부 진행


# =====================================================================
# [복습 노트] 이 파일 한 장 정리
# =====================================================================
#
#  ── 1. 데이터분석 개념 정리 ──────────────────────────────────────
#   이 파일에서 배운 '분석하는 생각'을 정리했습니다. 코드가 아니라 개념입니다.
#   1) 센서 여러 개를 하나의 표로 합치기 (column_stack)
#      뜻   : 센서별로 따로 든 1차원 배열 여러 개를 열로 세워 2차원 배열 하나로 만드는 것
#      왜   : 하나로 합쳐야 axis 로 열별 평균·최대를 한 줄에 구한다. 센서가 늘어도 변수가 늘지 않는다
#      예   : 사이클타임·실린더압력·주조압력·형체력 4개 -> shape (50, 4), size 200 (50 x 4)
#
#   2) 쌓는 방향이 의미를 바꾼다 (vstack · hstack · column_stack)
#      뜻   : vstack 은 위아래로(줄이 늘어남), hstack 은 좌우로(1차원이면 한 줄로 길어짐), column_stack 은 열로 세운다
#      왜   : 방향을 틀리면 오류 없이 의미 없는 평균이 나온다. 합치기는 개수가 같아야 하고, 하나가 모자라는 일은 현장에서 흔하다
#      예   : 센서 4개를 vstack 하면 (4, 50) 이라 센서가 '줄'이 된다. 길이 50 과 49 는 column_stack·vstack 이 ValueError,
#             hstack 만 오류 없이 이어 붙인다
#
#   3) 결측(빈 칸)과 nan
#      뜻   : 결측은 값이 비어 있는 것. nan 은 "숫자가 아님"을 숫자 자리에 넣어 두는 표시다(0 도 빈 글자도 아님)
#      왜   : 센서 신호 누락·기록 누락은 흔하다. loadtxt 는 빈 칸에서 멈추고 genfromtxt 는 nan 으로 채워 읽는다
#      예   : 유압쿨러 vibration 열에 빈 칸 6개. 결측 시점은 6 · 13 · 20 · 27 · 34 · 41
#
#   4) nan 이 만드는 조용한 오류
#      뜻   : nan 이 하나만 섞여도 mean·max·sum·std 는 nan. nan == nan 은 False 라 == 로 못 찾고, 비교도 전부 False
#      왜   : 프로그램은 멀쩡히 돌아서 모르고 지나간다. 찾을 땐 np.isnan, 계산할 땐 nan 짝 함수(nanmean 등)를 쓴다
#      예   : vib.mean() 은 nan. (vib < 0.6).sum() + (vib >= 0.6).sum() 은 전체 50 이 아니라 44 (nan 6개가 조용히 빠짐)
#
#   5) "몇 개로 나눈 평균인가" - nan 을 빼느냐 포함하느냐
#      뜻   : nanmean 은 nan 이 아닌 성한 값의 개수로 나눈 평균이다
#      왜   : 빼고 쓸지 포함해서 쓸지는 상황이 정한다. 계측 오류로 못 잰 값은 빼지만, 진동이 0 이어서 안 잡힌 경우는 포함해야 한다
#      예   : 성한 값 44개 / 전체 50. nansum / 44 가 nanmean 과 같고, nansum / 50 은 다르다. nanmean(vib)는 0.5660
#
#   6) 결측 채우기와 그 영향
#      뜻   : nan 을 그 열의 nanmean 으로 채우는 것
#      왜   : 편리하지만 채운 값은 측정값이 아니다. 평균은 그대로인데 표준편차는 줄어 데이터가 실제보다 모여 보인다
#      예   : 채운 뒤 평균 0.5660(같음) / 표준편차 0.1101(줄었음)
#
#   7) 센서마다 자(범위·단위)가 다르다
#      뜻   : 센서마다 값의 크기가 달라서 같은 기준을 그대로 쓰면 작은 값의 센서는 영원히 안 걸린다
#      왜   : 재기 전에 범위부터 보고, 같은 자로 맞춘 뒤 비교해야 한다
#      예   : "평균에서 2 이상 떨어지면 이상" 규칙으로는 진동이 0개. 그런데 고장 시점(status 1)인 47~50 의 진동은 0.91~0.96 으로 평소 0.5 대보다 높다
#
#   8) 정규화와 표준화 - 자를 통일하는 두 방법
#      뜻   : 정규화는 값을 0~1 로(최소 0, 최대 1), 표준화는 평균 0 · 표준편차 1 로 옮기는 것
#      왜   : 정규화는 새 값이 지금까지의 최대를 넘으면 1 을 넘는 약점이 있고, 표준화 값은 이상 탐지의 기준(Z-score)이 된다
#      예   : oil 의 새 값 62.0 은 지금까지 최대 57.9 를 넘어 정규화하면 1 보다 크다. np.clip 으로 묶을 수는 있지만 처리는 현장이 정한다
#
#   9) Z-score 와 3시그마 규칙
#      뜻   : Z = (값 - 평균) / 표준편차 = 평균에서 표준편차 몇 개만큼 떨어졌나. |Z| > 3 이면 이상으로 보는 관습
#      왜   : 좌우 대칭인 산 모양이면 |Z| > 3 은 전체의 0.3% 정도라 드물다는 근거다. 3 은 약속이지 자연법칙이 아니다(2 나 4 인 현장도 있다)
#      예   : 7-1 에서 0개였던 진동이, 표준화하면 시점 47~50 에서 3 을 넘는다. 위·아래를 같이 보려고 절댓값(np.abs)을 쓴다
#
#   10) 이상치가 자기를 숨긴다 (마스킹)
#      뜻   : 아주 큰 이상치가 평균과 표준편차를 함께 끌고 가서 다른 이상치가 기준 안으로 들어와 버리는 것
#      왜   : 기준(평균·표준편차)이 이상치에 오염되기 때문이다. 그래서 분석 전에 숫자를 눈으로 먼저 본다
#      예   : 사이클타임에서 눈으로 수상한 시점은 43 · 46 · 48 · 50. 그런데 50개 전부로 잰 1차 3시그마는 6170.0(시점 50) 하나뿐이고,
#             임계값을 2 로 낮춰도 개수가 그대로
#
#   11) 걸린 값을 빼고 다시 재기 (반복 제거)
#      뜻   : 걸린 값을 빼고 평균·표준편차를 다시 구해 다시 찾는 일을, 결과가 안 바뀔 때까지 반복하는 것
#      왜   : 큰 이상치를 빼야 가려졌던 것이 드러난다. 다만 반복할수록 표준편차가 줄어 기준이 예민해져 정상값까지 걸릴 수 있다
#      예   : 차수를 거듭하며 43 · 46 · 48 · 50 이 걸리고 결과가 안 바뀌면 멈춘다. 걸린 값은 '표시'일 뿐 지우는 게 아니다(실제 측정값일 수 있음)
#
#   12) 임계값 바꿔 보기와 IQR(사분위수) 검산
#      뜻   : 임계값(1.0 ~ 3.0)을 바꾸면 잡히는 개수가 달라진다. IQR 은 평균을 안 쓰고 q1 - 1.5*IQR 아래, q3 + 1.5*IQR 위를 이상으로 본다
#      왜   : 평균·표준편차가 아닌 다른 자로 검산하면 결과를 믿을 근거가 늘어난다. 이상치에도 덜 끌려간다
#      예   : IQR 로 한 번에 43 · 46 · 48 · 50 이 잡히는지, 10-3 마지막 차수의 답과 np.array_equal 로 비교한다
#
#  ── 2. 꼭 알아둘 코드 ────────────────────────────────────────────
#   이 파일에서 실제로 쓴 코드 중 앞으로도 계속 쓸 것. 중요한 순서. np. 는 import numpy as np 를 한 뒤의 이름입니다.
#   1) np.isnan(배열)  /  ~np.isnan(배열)
#      뜻   : 값마다 nan 인지 True/False 로 알려 준다 / ~ 는 뒤집기(nan 이 아닌 것)
#      예   : np.isnan(np.array([1.0, np.nan])).sum()  ->  1
#      실수 : (배열 == np.nan) 으로 찾으면 늘 False 라 0개가 나온다
#
#   2) np.nanmean(배열)  /  np.nanstd  /  np.nansum  /  np.nanmin  /  np.nanmax
#      뜻   : nan 을 건너뛰고 평균·표준편차·합·최소·최대를 낸다 (열별은 axis=0 을 같이 쓴다)
#      예   : np.nanmean(np.array([1.0, np.nan, 3.0]))  ->  2.0
#      실수 : 그냥 mean() 은 nan 이 하나만 있어도 nan. nansum 은 nan 을 0 처럼 취급한다
#
#   3) np.genfromtxt(파일, delimiter=",", skip_header=1, encoding="utf-8-sig")
#      뜻   : loadtxt 처럼 읽되 빈 칸을 nan 으로 채워 읽는다
#      실수 : 첫 줄 건너뛰기 이름이 loadtxt 는 skiprows, genfromtxt 는 skip_header 로 다르다
#
#   4) np.column_stack([a, b])  /  np.vstack([a, b])  /  np.hstack([a, b])  /  배열.T
#      뜻   : 열로 세워 2차원으로 / 위아래로 쌓기 / 좌우로 이어 붙이기 / 행과 열 맞바꾸기
#      예   : a, b 가 길이 3 이면 column_stack -> (3, 2), vstack -> (2, 3), hstack -> (6,)
#      실수 : column_stack([a, b]) 에서 [ ] 로 묶는 걸 빼먹는다. 길이가 다르면 hstack 만 오류 없이 이어 붙는다
#
#   5) 정규화·표준화 공식 (브로드캐스팅)
#      뜻   : (x - x.min()) / (x.max() - x.min()) 은 0~1 로, (x - x.mean()) / x.std() 는 평균 0 · 표준편차 1 로 옮긴다
#      예   : 값 하나(최솟값, 평균)를 배열 전체에서 한 번에 뺀다
#      실수 : nan 이 섞인 열은 nanmin·nanmax·nanmean·nanstd 로 바꿔야 한다
#
#   6) Z-score 로 이상 고르기  z = np.abs((x - 평균) / 표준편차)  /  (z > 3).sum()  /  시점배열[z > 3]
#      뜻   : 평균에서 표준편차의 몇 배 떨어졌나를 구해 임계값보다 큰 개수와 위치(시점)를 꺼낸다
#      예   : cycle[zabs > 3].astype(int)  ->  이상으로 잡힌 시점 번호들
#      실수 : nan 자리의 Z 는 nan 이고 비교가 False 라 조용히 빠진다
#
#   7) 배열[조건] = 값  /  np.where(조건, A, B)
#      뜻   : 조건이 참인 칸만 한꺼번에 덮어써 원본을 바꾼다 / 참이면 A, 아니면 B 로 채운 새 배열을 만든다(원본 그대로)
#      예   : vib[np.isnan(vib)] = np.nanmean(vib)  ->  nan 자리를 평균으로 채움
#      실수 : 원본이 바뀐다는 걸 잊고 뒤 코드가 nan 이 있다고 가정한다
#
#   8) np.argmax(배열)  /  np.argmin(배열)
#      뜻   : 가장 큰 값 · 가장 작은 값이 '몇 번째 자리'에 있는지 알려 준다 (max 는 값, argmax 는 자리)
#      예   : np.array([3, 9, 5]).argmax()  ->  1
#
#   9) np.ones(개수, dtype=bool)  +  mask  +  배열[mask]
#      뜻   : 전부 True 인 참/거짓 배열을 만들어 '남길 값'을 표시해 두고, 배열[mask] 로 남은 값만 꺼낸다
#      예   : mask = ~far  ->  이번 차수에 걸린 값을 빼고 다음 차수의 기준을 만든다
#
#   10) for turn in range(1, 6): ... if 같으면: break
#      뜻   : 최대 횟수까지 반복하다가 결과가 안 바뀌면 break 로 반복을 끝낸다
#      실수 : 최대 횟수를 안 두면 끝나지 않을 수 있다. 반복할수록 기준이 예민해지는 것도 기억한다
#
#   11) np.percentile(배열, [25, 75])  /  IQR = q3 - q1
#      뜻   : 줄 세웠을 때 25%·75% 지점의 값(사분위수) / 가운데 절반의 폭. 경계는 q1 - 1.5*IQR, q3 + 1.5*IQR
#      예   : q1, q3 = np.percentile(ct, [25, 75]);  far_iqr = (ct < low) | (ct > high)
#      실수 : 경계 두 개를 | (또는) 로 묶고 각 조건을 ( ) 로 감싼다
#
#   12) np.clip(값, 최소, 최대)
#      뜻   : 범위를 벗어난 값을 경계 값으로 잘라 맞춘다
#      예   : np.clip(1.2, 0, 1)  ->  1.0
#      실수 : 억지로 묶었을 뿐이다. 새 값을 어떻게 다룰지는 현장이 정한다
#
#   13) "%-10s %9.2f" % (값1, 값2)  /  tuple(배열)
#      뜻   : 글자 틀의 % 자리에 값을 차례로 끼워 넣는 옛 방식. %s 글자, %d 정수, %.4f 소수 넷째까지, %-10s 왼쪽 맞춤
#      예   : "%.2f 배" % 1.8  ->  1.80 배
#      실수 : 값이 둘 이상이면 ( ) 로 묶어야 한다. 배열을 넣으려면 tuple(배열) 로 바꾼다
#
#   14) a, b = 값1, 값2  (언패킹)
#      뜻   : 값 두 개를 변수 두 개에 한 번에 담는다
#      예   : mean0, sd0 = ct.mean(), ct.std()
#
#   15) np.array_equal(a, b)
#      뜻   : 모양과 값이 전부 같은가(True/False). 두 방법의 답이 같은지, 합친 배열이 원래와 같은지 검산할 때 쓴다
#      예   : np.array_equal(sensors[:, 0], ct)  ->  True
#
#   16) 글자.split(",")  /  open(경로, encoding=...).readline()  /  repr(값)
#      뜻   : 쉼표로 잘라 리스트로 / 첫 줄 읽기 / 눈에 안 보이는 글자까지 찍기
#      예   : "a,b,c".split(",")  ->  ['a', 'b', 'c']
#      실수 : 열 이름 줄에 숨은 글자(BOM)가 있을 수 있어 repr 로 확인하고 utf-8-sig 로 읽는다
#
#   17) os.makedirs(경로, exist_ok=True)
#      뜻   : 폴더를 만든다(이미 있어도 오류 없이 넘어감)
#
#   18) 01·02 단원에서 배운 것을 다시 쓴 것: np.loadtxt(usecols) / axis / shape / 불리언 인덱싱 / try-except / np.abs / np.median
#
#  ── 3. 함정과 기억할 문장 ────────────────────────────────────────
#   - nan 이 섞여도 오류는 안 난다. mean·max·sum·std 가 전부 nan 이 될 뿐이라 알아채기 어렵다
#   - nan == nan 은 False. nan 은 == 로 못 찾고 np.isnan 으로 찾는다. 모든 비교에서 False 라 조건 개수에서 조용히 빠진다
#   - hstack 은 길이가 달라도 안 터지고, vstack 하면 열별 평균이 의미가 없는데도 오류가 안 난다. 합친 뒤 shape 를 꼭 본다
#   - nan 을 빼느냐 포함하느냐는 상황이 정한다. nanmean 이 몇 개로 나눈 평균인지 확인한다
#   - 평균을 내려고 nan 을 0 으로 채우지 않는다. 0 이 진짜 값이 되어 평균이 내려간다(0.5660 -> 0.4981). 건너뛰려면 nanmean
#   - (조건).sum() 은 개수, 배열[조건].sum() 은 값의 합. 무엇을 원하는지 먼저 정하고 고른다
#   - 배열[조건] = 값 은 원본을 직접 바꾼다. 그 뒤로 그 배열에는 nan 이 없다
#   - 평균·표준편차는 큰 이상치에 끌려간다. 눈으로 먼저 보고, 중앙값·IQR 같은 다른 자로 검산한다
#   - 3시그마의 3 은 약속이다. 2 와 3 의 개수가 같은 건 운이 좋은 경우다(현업에서는 거의 없다)
#   - 반복 제거를 오래 돌리면 정상값도 걸린다. 걸린 값은 '이상 표시'일 뿐 지우는 게 아니다. 판단은 현장이 한다
#   - 정규화는 새 값이 최대를 넘으면 1 을 넘는다. np.clip 은 억지 처리일 뿐이다
# =====================================================================

# =====================================================================
# [스스로 확인] 4문제 - 먼저 풀고, 아래 [스스로 확인 — 정답] 으로 내려가 맞춰 보세요
# =====================================================================
#  문제 1. 이 코드는 무엇을 찍나요? (세 값을 차례로)
#      a = np.array([2.0, np.nan, 4.0])
#      print(a.mean(), np.nanmean(a), pd.Series(a).mean())     # pd 는 import pandas as pd
#    (덧) nan 을 0 으로 채운 np.where(np.isnan(a), 0, a).mean() 은 몇이고, 왜 '진짜 평균' 이 아닌가요?
#
#  문제 2. v = np.array([0.5, np.nan, 0.7, 0.9]) 일 때 각 줄의 결과는?
#      (가) (v > 0.6).sum()
#      (나) v[v > 0.6].sum()
#      (다) (v > 0.6).sum() + (v <= 0.6).sum()
#
#  문제 3. 빈 칸이 섞인 센서 CSV 에서 "진동 평균과, 빈 칸이 몇 개였는지" 를 보고하려 합니다.
#          알맞은 순서는? (하나)
#      ㄱ. np.loadtxt 로 읽기 -> .mean()
#      ㄴ. np.genfromtxt 로 읽기 -> shape 확인 -> np.isnan(열).sum() -> np.nanmean(열)
#      ㄷ. np.genfromtxt 로 읽기 -> nan 을 0 으로 채우기 -> .mean()
#      ㄹ. np.genfromtxt 로 읽기 -> .mean() -> 나온 값을 그대로 보고
#
#  문제 4. 사이클타임 ct 에 아주 큰 값 하나가 섞여 평균·표준편차가 끌려가, Z-score 로는 다른
#          이상치가 숨습니다. 평균을 안 쓰는 자로 검산하려면 어떤 함수를 어떤 순서로 쓰나요?
#          (함수 이름과 순서만 한두 줄로)
# =====================================================================

# =====================================================================
# [스스로 확인 — 정답]
# =====================================================================
#  1. nan 3.0 3.0
#     NumPy 의 mean 은 nan 하나에 nan, nanmean 과 Pandas mean 은 nan 을 건너뛰고 (2+4)/2.
#     (덧) 2.0. 0 이 '측정값' 처럼 더해지고 분모도 3 이 되어 (2+0+4)/3 으로 내려갑니다.
#     틀렸다면 -> [5] (237행) 와 [6] (276행) 의 '평균 세 가지' 메모, 6-1번 '전체 50' 줄
#  2. (가) 2   (나) 1.6   (다) 3
#     (가) 는 참인 칸의 개수, (나) 는 그 칸 값 0.7 + 0.9 의 합. (다) 가 4 가 아닌 건
#     nan 이 어떤 비교에서도 False 라 양쪽 어디에도 안 세지기 때문입니다.
#     틀렸다면 -> [5-3] (266행) 메모, [9-1] 끝의 "nan 은 비교에서 False" 설명 (514행)
#  3. ㄴ
#     ㄱ 은 빈 칸에서 ValueError 로 멈춤. ㄷ 은 평균이 내려감(문제 1 덧). ㄹ 은 nan 이 나와 쓸 수 없음.
#     shape 확인은 값을 안 바꾸지만 "제대로 읽혔나" 를 알려 주고, isnan 개수는 보고할 분모(성한 값 수)가 됩니다.
#     틀렸다면 -> [4] (196행) 와 [6] (276행), 실습 ① (319행)
#  4. q1, q3 = np.percentile(ct, [25, 75]) -> iqr = q3 - q1
#     -> far = (ct < q1 - 1.5 * iqr) | (ct > q3 + 1.5 * iqr) -> far.sum() 로 개수, tick[far] 로 시점
#     개수는 (조건).sum(), 어느 시점인지는 배열[조건] - 문제 2 와 같은 구분입니다.
#     틀렸다면 -> [10] (518행) 와 [11-1] (606행)
# =====================================================================
