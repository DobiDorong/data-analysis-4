# =====================================================================
#  02 NumPy 배열과 묶음 계산 실습 8문제 -- 배열 만들기부터 axis 까지 -- 정답
# =====================================================================
#  푸는 법)
#   1. 정답 파일입니다. 저장소 폴더에서 돌려 문제 파일의 칸과 비교합니다.
#        맥      python3 실습/정답/02_Numpy_배열과_묶음계산_정답.py
#        윈도우  python 실습\정답\02_Numpy_배열과_묶음계산_정답.py
#   2. 「이렇게 나오면 맞습니다」 칸과 숫자가 같으면 맞습니다(칸 맞춤은 참고).
#   3. 변수 이름은 직접 지으세요. ★ 는 돌리기 전에 답부터 적어 보라는 뜻입니다.
#   4. 쓰는 도구 줄에 함수 모양을 적어 뒀습니다. 외우지 말고 보고 쓰세요.
#      더 막히면 힌트에 적힌 교안 파일의 [섹션 번호]를 열어 같은 모양을 찾으세요.
#  01·02 교안에서 배운 도구만 씁니다. (column_stack·nan 함수는 03 단원)
#  import numpy as np 도 이미 써 뒀습니다. 파일을 읽어 둔 변수가 미리 적혀 있는 문제도 있습니다.
# =====================================================================

import os
import numpy as np

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 줄들은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 파일은 "16_welding.csv" 처럼 이름만으로 읽습니다.

# =====================================================================
# [02-1] (1/8) 규칙적인 배열 만들기와 모양 묻기
# =====================================================================
seq = np.arange(1, 11)
ref = np.linspace(20, 100, 5)
zero4 = np.zeros(4)
miss4 = np.full(4, -1)
print("seq:", seq)
print("ref:", ref)
print("zero4:", zero4, "/ miss4:", miss4)
print("seq 모양:", seq.shape, seq.ndim, seq.size, seq.dtype)
print("ref dtype:", ref.dtype)
# 해설: arange 는 간격을 정하고 끝값을 포함하지 않아서 1~10 을 만들려면 끝을 11 로 줍니다. linspace 는 개수를 정하고 끝값이 들어갑니다.
#       zeros 는 소수(0.)로, full(4, -1) 은 준 값의 자료형(정수)으로 만들어집니다. linspace 는 항상 소수입니다.
#       자주 하는 실수: seq.shape() 처럼 괄호를 붙이면 TypeError 입니다. shape·ndim·size·dtype 은 이미 가진 정보입니다.
print()


# =====================================================================
# [02-2] (2/8) 조용한 함정 -- 정수 배열에 소수를 넣으면
# =====================================================================
oven = np.array([861, 858, 859])
raw = np.array([-2.7, -1.2, 1.2, 3.8])
oven[0] = 861.9
print("정수 배열에 소수 넣기:", oven, oven.dtype)
oven_f = oven.astype(float)
oven_f[0] = 861.9
print("소수 배열에 넣기:", oven_f)
print("astype(int):", raw.astype(int))
print("np.round   :", np.round(raw))
print("np.floor   :", np.floor(raw))
print("나눗셈 dtype:", (oven / 2).dtype, "/ raw 그대로:", raw)
# 해설: 정수 배열 칸은 정수만 담아서 861.9 가 861 로 잘립니다. 소수 값을 넣을 거면 처음부터 소수 배열이어야 합니다.
#       astype(int) 는 반올림이 아니라 소수점 아래를 떼는 것(0 쪽으로)이라 -2.7 이 -2 가 됩니다. 반올림은 np.round, 내림은 np.floor 입니다.
#       자주 하는 실수: oven.astype(float) 만 쓰고 결과를 변수에 안 받으면 oven 은 그대로입니다. 새 배열을 돌려주기 때문입니다.
#       나눗셈(/)은 정수 배열 oven 이어도 결과가 소수(float64)입니다. 나누면 소수가 생길 수 있어서입니다(교안 [3-1]).
print()


# =====================================================================
# [02-3] (3/8) CSV 를 배열로 읽고 필요한 칸 꺼내기
# =====================================================================
cols = ["용접전압", "용접전류", "통전전압", "통전전류", "가압력", "판정"]
weld = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, encoding="utf-8-sig")
print("shape:", weld.shape, "/ dtype:", weld.dtype)
press = weld[:, 4]
print("가압력 앞 5개:", press[:5])
print("마지막 줄:", weld[-1].astype(int))
print("2~4번 줄, 1~3번 열")
print(weld[2:5, 1:4])
print("접은 shape:", press.reshape(-1, 9).shape)
try:
    press.reshape(10, 17)
except ValueError as e:
    print("reshape(10, 17):", type(e).__name__, "-", e)
# 해설: skiprows=1 이 없으면 열 이름 줄을 숫자로 읽으려다 ValueError 가 납니다. 그리고 파일이 162줄이라 (162, 6) 입니다.
#       배열[2:5, 1:4] 는 쉼표 앞이 행, 뒤가 열이고 둘 다 끝 번호는 안 들어갑니다. 그래서 3줄 x 3열이 나옵니다.
#       자주 하는 실수: reshape 는 칸 수가 맞아야 합니다. 162 = 18 x 9 라서 (-1, 9) 는 되고 10 x 17 = 170 은 안 됩니다.
print()


# =====================================================================
# [02-4] (4/8) 브로드캐스팅 -- 단위 바꾸기와 같은 자로 맞추기
# =====================================================================
weld = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, encoding="utf-8-sig")
cols = ["용접전압", "용접전류", "통전전압", "통전전류", "가압력", "판정"]
cur = weld[:, 3]
print("kA 앞 3개:", np.round(cur[:3] / 1000, 2))
scaled = (cur - cur.min()) / (cur.max() - cur.min())
print("정규화 최소", scaled.min(), "/ 최대", scaled.max(), "/ 개수", scaled.size)
z = (cur - cur.mean()) / cur.std()
print("표준화 평균이 0 에 가까운가:", abs(z.mean()) < 1e-9, "/ 표준편차:", round(z.std(), 2))
print("|z| > 3 :", (np.abs(z) > 3).sum(), "개")
# 해설: 배열 하나를 숫자 하나로 나누거나 빼면 모든 칸에 한 번에 적용됩니다(브로드캐스팅). for 가 필요 없습니다.
#       정규화는 범위를 0~1 로, 표준화는 평균 0·표준편차 1 로 옮깁니다. 표준화 평균은 0.0000000000000001 같은 아주 작은 값이라 == 0 으로 비교하면 틀립니다.
#       자주 하는 실수: 괄호를 빼서 cur - cur.min() / (...) 로 쓰면 나눗셈이 먼저 계산돼 엉뚱한 값이 나옵니다. 안쪽 뺄셈에 괄호를 꼭 칩니다.
print()


# =====================================================================
# [02-5] (5/8) 조건으로 줄 고르기와 세기
# =====================================================================
weld = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, encoding="utf-8-sig")
cols = ["용접전압", "용접전류", "통전전압", "통전전류", "가압력", "판정"]
press = weld[:, 4]
judge = weld[:, 5]
low = press < 7000
print(f"가압력 7000 미만: {low.sum()}건 ({low.mean():.1%})")
print("판정 0 :", (judge == 0).sum(), "줄")
print("그리고:", (low & (judge == 0)).sum(), "건 / 또는:", (low | (judge == 0)).sum(), "건")
print("가압력 낮은 줄 앞 3개")
print(weld[low][:3])
print("번호:", np.where(low)[0][:5])
# 해설: (조건).sum() 은 True 를 1 로 세어 건수, .mean() 은 비율입니다. 조건에 맞는 줄을 통째로 보려면 weld[조건] 처럼 2차원 배열에 넣습니다.
#       and/or 가 아니라 & | 를 쓰고, 각 조건을 ( ) 로 감싸야 합니다. (judge == 0) 의 괄호를 빼면 오류가 납니다.
#       자주 하는 실수: 두 조건이 겹쳐 보여도 그 숫자만으로 원인이라고 단정하면 안 됩니다. 현장에 확인할 일입니다.
print()


# =====================================================================
# [02-6] (6/8) 통계 한 번에 -- 평균 · 중앙값 · axis
# =====================================================================
weld = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, encoding="utf-8-sig")
cols = ["용접전압", "용접전류", "통전전압", "통전전류", "가압력", "판정"]
for i in range(len(cols)):
    c = weld[:, i]
    print(f"{cols[i]:<6} 평균 {c.mean():>8.2f} 중앙값 {np.median(c):>8.2f} 표준편차 {c.std():>8.2f}")
print("열별:", len(weld.mean(axis=0)), "개 / 행별:", len(weld.mean(axis=1)), "개")
print("검산:", round(weld[0].sum() / 6, 2), round(weld.mean(axis=1)[0], 2))
press = weld[:, 4]
print("가압력 std:", round(press.std(), 4), "/ ddof=1:", round(press.std(ddof=1), 4))
# 해설: axis=0 은 위에서 아래로 훑어 "열별" 6개, axis=1 은 "행별" 162개입니다. 개수로 확인하는 습관이 가장 빠른 검산입니다.
#       가압력은 낮은 쪽으로 튄 줄 때문에 평균이 중앙값보다 작아집니다. 평균 하나로는 이런 치우침이 안 보입니다.
#       자주 하는 실수: 정사각형 배열에서는 axis 를 바꿔 써도 개수가 같아 모르고 지나갑니다. 손으로 한 줄 검산이 필요한 이유입니다. 그리고 NumPy std 는 ddof=0, Pandas 는 ddof=1 이 기본입니다.
print()


# =====================================================================
# [02-7] (7/8) 판정별로 나눠 열마다 평균 비교하기 (조합)
# =====================================================================
weld = np.loadtxt("16_welding.csv", delimiter=",", skiprows=1, encoding="utf-8-sig")
cols = ["용접전압", "용접전류", "통전전압", "통전전류", "가압력", "판정"]
m1 = weld[:, 5] == 1
m0 = ~m1
print("줄 수:", m1.sum(), m0.sum(), "/ 합이 전체와 같은가:", m1.sum() + m0.sum() == len(weld))
mean1 = weld[m1][:, :5].mean(axis=0)
mean0 = weld[m0][:, :5].mean(axis=0)
best_name = ""
best_gap = -1
for i in range(5):
    gap = abs(mean1[i] - mean0[i]) / mean0[i] * 100
    print(f"{cols[i]:<6} {mean1[i]:>9.2f} {mean0[i]:>9.2f} {gap:>6.2f}%")
    if gap > best_gap:
        best_gap = gap
        best_name = cols[i]
print("가장 크게 갈리는 열:", best_name)
# 해설: ~m1 은 True/False 를 뒤집습니다. 두 마스크의 합이 전체와 맞는지 검산해야 줄이 새지 않았다고 믿을 수 있습니다.
#       weld[m1] 로 줄을 먼저 고르고, [:, :5] 로 열을 자른 뒤 mean(axis=0) 을 합니다. 순서를 바꿔 weld[:, :5][m1] 로 써도 같습니다.
#       자주 하는 실수: 평균 차이가 크다고 판정의 원인이라고 말할 수는 없습니다. 열마다 단위·크기가 달라 %로 맞춰 본 것이고, 의미는 현장 확인이 필요합니다.
print()


# =====================================================================
# [02-8] (8/8) 종합 -- 튄 값은 평균으로는 숨고 표준화로 드러난다
# =====================================================================
tick = np.loadtxt("11_diecasting_series.csv", delimiter=",", skiprows=1, usecols=0, encoding="utf-8-sig")
ct = np.loadtxt("11_diecasting_series.csv", delimiter=",", skiprows=1, usecols=1, encoding="utf-8-sig")
cyl = np.loadtxt("11_diecasting_series.csv", delimiter=",", skiprows=1, usecols=2, encoding="utf-8-sig")
print(f"사이클타임 평균 {ct.mean():.2f} / 중앙값 {np.median(ct):.2f}")
print(f"실린더압력 평균 {cyl.mean():.2f} / 중앙값 {np.median(cyl):.2f}")
for name, x in (("사이클타임", ct), ("실린더압력", cyl)):
    z = (x - x.mean()) / x.std()
    far = np.abs(z) > 2
    print(f"{name} |z|>2: {far.sum()}개 / 시점 {tick[far].astype(int)}")
z_ct = (ct - ct.mean()) / ct.std()
print("사이클타임 값:", ct[np.abs(z_ct) > 2])
# 해설: 사이클타임은 극단값 몇 개가 평균을 끌어올려 평균(201.21)과 중앙값(22.60)이 크게 갈립니다. 평균만 보면 "평소 값"을 잘못 잡습니다.
#       시점은 소수(3.0)로 읽히므로 .astype(int) 로 정수로 바꿔 찍으면 보기 좋습니다. tick[far] 는 조건이 참인 시점만 고릅니다.
#       자주 하는 실수: 극단값이 크면 표준편차도 커져서 다른 튄 값이 z 에서 작게 나올 수 있습니다(03 단원 [10]에서 다룹니다). 2 시그마라는 기준도 사람이 정한 약속입니다.
print()
