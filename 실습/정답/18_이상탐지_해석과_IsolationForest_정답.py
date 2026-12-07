# =====================================================================
#  18 이상탐지 실습 8문제 -- 정상 기준선부터 IsolationForest 점검 목록까지  (정답)
# =====================================================================
#  푸는 법)
#   1. 정답 파일입니다. 먼저 문제 파일을 직접 풀어 본 뒤에 비교용으로 보세요.
#        맥      python3 실습/정답/18_이상탐지_해석과_IsolationForest_정답.py
#        윈도우  python 실습\정답\18_이상탐지_해석과_IsolationForest_정답.py
#   2. 「이렇게 나오면 맞습니다」 칸과 글자 하나까지 같으면 맞습니다.
#      칸 안의 ( ) 줄은 설명입니다. 화면에는 안 나옵니다.
#   3. 변수 이름은 직접 지으세요. ★ 는 돌리기 전에 답부터 적어 보라는 뜻입니다.
#   4. 함수 이름이 기억 안 나도 괜찮습니다. 문제마다 「쓰는 도구」 칸에 쓰는 모양을 적어 뒀고,
#      「힌트」 에 교안 18 파일(18_이상탐지_해석과_IsolationForest.py)의 어느 섹션을 보면 되는지 적어 뒀습니다.
#   5. [18-1]~[18-7] 은 교안 18 과 같은 설비 소리 표(26_mimii_features.csv · 26_mimii_new.csv)를 씁니다.
#      교안과 같은 표에서 열 · 임계값 · 설정값을 바꿔 따라 해 보는 문제입니다. [18-7] 은 파일을 저장합니다(outputs/실습/ 아래).
#      [18-8] 만 다른 데이터(19_ai4i_샘플.csv, 공작기계)를 씁니다. 다른 표에서도 같은 결론이 나는지 확인하는 문제입니다.
#   6. scikit-learn 이 필요합니다. 없으면 터미널에서 pip install scikit-learn (맥은 pip3).
#      「이렇게 나오면 맞습니다」 의 숫자는 scikit-learn 1.9.1 에서 돌린 값입니다. 다른 판에서는 IsolationForest 숫자가 조금 다를 수 있습니다.
# =====================================================================

import os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 두 줄은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 아래처럼 파일 이름만 적어도 읽힙니다.

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

# 문제에 쓸 표 세 개를 미리 읽어 뒀습니다.
df = pd.read_csv("26_mimii_features.csv", encoding="utf-8-sig")  # 설비 소리 220행 4열. label 0 정상 · 1 이상 (교안 18 의 주 데이터)
new = pd.read_csv("26_mimii_new.csv", encoding="utf-8-sig")  # 새 측정 40행 3열. label 없음 ([18-7] 에서)
mc = pd.read_csv("19_ai4i_샘플.csv", encoding="utf-8-sig")  # 공작기계 800행 8열. 고장여부 0 / 1 ([18-8] 에서)
# 위 읽기 세 줄도 써 뒀습니다.

FEATURES = ["rms", "spectral_centroid", "zero_crossing_rate"]  # 특징 세 개 (세기 · 톤 · 거칠기)
NAMES = {"rms": "세기(rms)", "spectral_centroid": "톤", "zero_crossing_rate": "거칠기"}  # 정비 문장에 쓸 우리말 이름
SEED = 42  # 무작위 고정값. IsolationForest 를 만들 때마다 random_state=SEED 로 넣으세요


# =====================================================================
# [18-1] (1/8) 표를 열고, 정상과 이상이 특징마다 겹치는지 보기
# =====================================================================
#  쓰는 도구 : df.shape · df.isna().sum().sum() · df.duplicated().sum() · s.value_counts().to_dict() · (조건).mean() · df.groupby("label")[목록].median() · df[df["label"] == 0] · s.between(a, b)
#
#  교안 [1] · [2] 는 '이상 줄이 정상 범위 안에 몇 개' 와 무리별 '평균' 을 봤습니다. 이번엔 방향을 바꿔 '정상 줄이 이상 범위 안에 몇 개' 와
#  무리별 '중앙값' 을 봅니다. 숫자가 달라도 결론(특징 하나로는 못 가른다)이 같은지 확인합니다.
#
#  주어진 것)  df · FEATURES
#  할 일)
#    1. 크기 · 빈 칸 합계 · 중복 줄 수를 한 줄로 출력하세요.
#    2. label 분포를 사전 모양으로, '전부 정상' 이라고만 찍었을 때의 정확도(%)를 소수 첫째 자리까지 출력하세요.
#    3. label 무리별 세 특징의 중앙값 표를 출력하세요. (rms · zero_crossing_rate 는 소수 넷째, spectral_centroid 는 소수 첫째)
#    4. 정상 줄(normal)과 이상 줄을 나누고, 특징마다 "정상 180줄 중 이상의 최솟값~최댓값 안에 드는 줄 수" 를 출력하세요.
#    -> 아래 화면처럼 9줄
#
#  ★ 정상 180줄 중 이상 범위 안에 드는 줄이 가장 적은 특징은 무엇일까요? 그래도 0 줄일까요?
#
#  ── 힌트 ── 교안 18 파일 [1] · [2] 참고. (조건).mean() 은 True 의 비율(0~1)입니다. between(a, b) 는 a 와 같거나 크고 b 와 같거나 작으면 True, .sum() 하면 개수입니다.
#

# TODO: 여기에 코드를 쓰세요

print("크기:", df.shape, "/ 빈 칸:", int(df.isna().sum().sum()), "/ 중복 줄:", int(df.duplicated().sum()))
print("label 분포:", df["label"].value_counts().to_dict(), "/ 전부 정상이라 찍으면:", round((df["label"] == 0).mean() * 100, 1), "%")
print(df.groupby("label")[FEATURES].median().round({"rms": 4, "spectral_centroid": 1, "zero_crossing_rate": 4}).to_string())
normal = df[df["label"] == 0]
anomaly = df[df["label"] == 1]
for col in FEATURES:
    inside = normal[col].between(anomaly[col].min(), anomaly[col].max())
    print(col, "| 정상", len(normal), "줄 중 이상 범위 안:", int(inside.sum()), "줄")

# 해설: 중앙값도 평균(교안 [2])처럼 이상 무리가 세 특징 모두 큽니다. 무리 사이 차이는 보이지만, 그것만으로 줄 하나를 가를 수는 없습니다.
#       rms 도 정상 180줄 중 64줄이 이상 범위 안에 있습니다. 톤 171줄 · 거칠기 159줄은 거의 다 겹칩니다. 어느 특징도 0 이 아닙니다.
#       교안 [1] 은 반대 방향(이상 40줄 중 정상 범위 안 15 · 27 · 36)을 셌습니다. 방향을 바꿔도 '겹친다' 는 결론은 같습니다.
#       자주 하는 실수: normal 을 df["label"] == 0 으로만 쓰는 것. 그건 True/False 열이고, df[...] 로 한 번 더 감싸야 줄이 골라집니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    크기: (220, 4) / 빈 칸: 0 / 중복 줄: 0
#    label 분포: {0: 180, 1: 40} / 전부 정상이라 찍으면: 81.8 %
#              rms  spectral_centroid  zero_crossing_rate
#    label
#    0      0.0490             1975.9              0.0932
#    1      0.0986             2546.2              0.1222
#    rms | 정상 180 줄 중 이상 범위 안: 64 줄
#    spectral_centroid | 정상 180 줄 중 이상 범위 안: 171 줄
#    zero_crossing_rate | 정상 180 줄 중 이상 범위 안: 159 줄
# ---------------------------------------------------------------------


# =====================================================================
# [18-2] (2/8) 톤(spectral_centroid)으로 정상 기준선과 Z-score
# =====================================================================
#  쓰는 도구 : normal[열].mean() · normal[열].std() · round(값, 1) · (df[열] - 평균) / 표준편차 · s.abs() · df.sort_values(열, ascending=False).head(3) · s.min() · s.max()
#
#  교안 [3] · [4] 는 rms 로 했습니다. 같은 일을 톤으로 합니다. 기준을 정상 줄로 세울 때와 이상까지 섞어 세울 때를 비교하고,
#  정상 기준으로 220줄 전체에 Z 를 매깁니다.
#
#  주어진 것)  normal (아래 한 줄, [18-1] 과 같은 표)
#  할 일)
#    1. 톤의 평균 · 표준편차를 정상 기준과 전체 기준으로 각각 소수 첫째 자리까지 출력하고, 표준편차가 몇 배가 됐는지(소수 둘째)도 출력하세요.
#    2. 정상 기준 Z 를 df["z_tone"] 열로, 그 절댓값을 df["z_tone_abs"] 열로 만드세요.
#    3. z_tone_abs 가 큰 순서로 3줄의 spectral_centroid · z_tone · label 을 보이세요. (z_tone 은 소수 둘째, 줄 번호 없이)
#    4. z_tone 의 범위(최솟값 ~ 최댓값)를 소수 둘째 자리까지 출력하세요.
#    -> 아래 화면처럼 7줄
#
#  ★ rms 는 이상을 섞으면 표준편차가 2.08배였습니다(교안 [3]). 톤은 그보다 클까요, 작을까요?
#
#  ── 힌트 ── 교안 18 파일 [3] · [4] 참고. 기준은 normal 로 구하고, 빼고 나누는 계산은 df 전체에 합니다. 방향을 빼고 크기만 보려면 .abs().
#
normal = df[df["label"] == 0]  # 정상 180줄

# TODO: 여기에 코드를 쓰세요

mu, sd = normal["spectral_centroid"].mean(), normal["spectral_centroid"].std()
print("정상 기준:", round(mu, 1), round(sd, 1))
print("전체 기준:", round(df["spectral_centroid"].mean(), 1), round(df["spectral_centroid"].std(), 1),
      "-> 표준편차가", round(df["spectral_centroid"].std() / sd, 2), "배")
df["z_tone"] = (df["spectral_centroid"] - mu) / sd
df["z_tone_abs"] = df["z_tone"].abs()
top3 = df.sort_values("z_tone_abs", ascending=False).head(3)[["spectral_centroid", "z_tone", "label"]]
print(top3.round({"z_tone": 2}).to_string(index=False))
print("Z 범위:", round(df["z_tone"].min(), 2), "~", round(df["z_tone"].max(), 2))

# 해설: 톤은 이상을 섞어도 표준편차가 1.37배(rms 는 2.08배)입니다. 이상 무리가 정상 무리와 많이 겹쳐서 덜 부풉니다.
#       그래도 부푸는 건 같습니다. 기준은 늘 정상 줄로만 세웁니다. 평균은 1979.1 -> 2070.2 로 끌려갑니다.
#       가장 튄 세 줄은 모두 label 1 이고 평균보다 높은 쪽입니다. 톤의 Z 최댓값은 4.50 으로, rms 의 9.01(교안 [4])보다 훨씬 작습니다.
#       z_tone_abs 로 정렬한 이유: '얼마나 멀리' 의 순서는 절댓값으로 셉니다. z_tone 으로 정렬하면 아래로 튄 값이 맨 뒤로 갑니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    정상 기준: 1979.1 239.2
#    전체 기준: 2070.2 327.8 -> 표준편차가 1.37 배
#     spectral_centroid  z_tone  label
#                3055.9    4.50      1
#                2950.1    4.06      1
#                2924.1    3.95      1
#    Z 범위: -2.42 ~ 4.5
# ---------------------------------------------------------------------


# =====================================================================
# [18-3] (3/8) 톤 임계값 2 · 2.5 · 3 을 맞춤 · 놓침 · 헛맞춤으로 채점
# =====================================================================
#  쓰는 도구 : picked = z_abs > cut · (picked & truth).sum() · (~picked & truth).sum() · (picked & ~truth).sum() · (~truth).sum() · for cut in (2, 2.5, 3)
#
#  톤 |Z| 가 임계값을 넘으면 '이상' 으로 표시합니다. 교안 [5] 는 2 와 3 만 봤습니다. 사이의 2.5 까지 세 다이얼을 비교합니다.
#
#  주어진 것)  truth (label 이 1 이면 True) · z_abs (톤의 정상 기준 |Z|, [18-2] 와 같은 값) - 아래 두 줄
#  할 일)
#    1. 임계값 2 · 2.5 · 3 마다 잡은 줄 · 맞춤 · 놓침 · 헛맞춤을 한 줄씩 출력하세요.
#    2. 같은 줄 끝에 "정상 180줄 중 선을 넘은 비율(%)" 을 소수 첫째 자리까지 붙이세요. (헛맞춤 / 정상 줄 수)
#    -> 아래 화면처럼 3줄
#
#  ★ 톤 하나로 임계값 3 이면 이상 40줄 중 몇 줄을 맞힐까요? rms 하나(맞춤 23, 교안 [5])보다 많을까요?
#
#  ── 힌트 ── 교안 18 파일 [5] 참고. True 는 1 이라 (조건).sum() 은 개수입니다. ~ 는 뒤집기, & 는 둘 다. and · or 를 쓰면 에러가 납니다.
#
truth = df["label"] == 1
z_abs = ((df["spectral_centroid"] - normal["spectral_centroid"].mean()) / normal["spectral_centroid"].std()).abs()
# 위 z_abs 줄은 안쪽부터 읽으면: ① 톤에서 정상 평균을 빼고 ② 정상 표준편차로 나눠 Z ③ .abs() 로 크기만. [18-2] 의 z_tone_abs 와 같은 값입니다.

# TODO: 여기에 코드를 쓰세요

for cut in (2, 2.5, 3):
    picked = z_abs > cut
    rate = round((picked & ~truth).sum() / (~truth).sum() * 100, 1)
    print("임계값", cut, "| 잡은 줄", int(picked.sum()), "· 맞춤", int((picked & truth).sum()),
          "· 놓침", int((~picked & truth).sum()), "· 헛맞춤", int((picked & ~truth).sum()), "| 정상 중 넘은 비율", rate, "%")

# 해설: 톤 하나로 임계값 3 이면 맞춤 15 · 놓침 25 입니다. rms 하나(맞춤 23 · 놓침 17)보다 못합니다. 톤은 정상과 더 많이 겹치는 특징입니다([18-1]).
#       임계값을 3 -> 2.5 -> 2 로 내리면 맞춤 15 -> 19 -> 22, 헛맞춤 1 -> 2 -> 8. 2.5 까지는 헛맞춤이 거의 안 늘고, 2 에서 크게 늡니다.
#       다이얼은 2 와 3 만 있는 게 아닙니다. 사이 값도 직접 세어 보고 놓침 · 헛맞춤 중 무엇이 더 아픈지로 고릅니다.
#       정상 줄이 넘은 비율 4.4% · 1.1% · 0.6% 는 종 모양일 때(2 에서 약 5%, 3 에서 약 0.3%)와 비슷한 크기입니다. 그래도 내 데이터에서는 직접 셉니다.
#       자주 하는 실수: picked.sum() 을 맞춤으로 읽는 것. 잡은 줄에는 헛맞춤도 섞여 있습니다. truth 와 & 로 겹쳐야 맞춤입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    임계값 2 | 잡은 줄 30 · 맞춤 22 · 놓침 18 · 헛맞춤 8 | 정상 중 넘은 비율 4.4 %
#    임계값 2.5 | 잡은 줄 21 · 맞춤 19 · 놓침 21 · 헛맞춤 2 | 정상 중 넘은 비율 1.1 %
#    임계값 3 | 잡은 줄 16 · 맞춤 15 · 놓침 25 · 헛맞춤 1 | 정상 중 넘은 비율 0.6 %
# ---------------------------------------------------------------------


# =====================================================================
# [18-4] (4/8) 세 특징 종합 판정(임계값 2.5)과 숨은 이상의 정비 문장
# =====================================================================
#  쓰는 도구 : zt.abs() > 2.5 · (표).sum() · (표).any(axis=1) · zt.abs().max(axis=1) · zt.abs().idxmax(axis=1) · s.nlargest(3).index · zt.loc[i, 열] · NAMES[열] · f"{값:.1f}"
#
#  교안 [6] 은 세 특징 중 하나라도 |Z| > 3 이면 이상으로 합쳤습니다(맞춤 37 · 놓침 3 · 헛맞춤 2). 임계값을 2.5 로 낮추면 어떻게 되는지 봅니다.
#  이어서 rms 로는 3칸 안인데 종합으로 걸린 '숨은 이상' 중 가장 많이 벗어난 3줄을 정비 문장으로 씁니다(교안 [7] 은 rms 로 걸린 줄만 썼습니다).
#
#  주어진 것)  zt (세 특징의 정상 기준 Z 표, 220행 3열) · truth · NAMES - 아래 한 줄
#  할 일)
#    1. 특징마다 |Z| > 2.5 인 줄 수를 사전 모양으로 출력하세요.
#    2. 하나라도 넘은 줄(종합 이상)의 수와 맞춤 · 놓침 · 헛맞춤을 한 줄로 출력하세요.
#    3. 종합 이상이면서 rms 의 |Z| 가 3 이하인 줄을 '숨은 이상 후보' 로 고르고, 그 줄 수를 출력하세요.
#    4. 후보 중 세 특징 |Z| 의 최댓값이 큰 3줄을 골라, 줄마다 "N번: 톤 평소보다 X.X칸 위 - 점검 권장 (label 1)" 모양으로 출력하세요.
#       특징 = |Z| 가 가장 큰 특징(NAMES 로 우리말), 칸 = 그 |Z|, 방향 = 그 Z 가 양수면 위, 음수면 아래.
#    -> 아래 화면처럼 6줄
#
#  ★ 임계값을 2.5 로 낮추면 놓침이 0 이 될까요? 헛맞춤은 몇 줄쯤 늘까요?
#
#  ── 힌트 ── 교안 18 파일 [6] · [7] · [8] 참고. (표 > 2.5).any(axis=1) 은 줄마다 '하나라도 넘었나' 입니다. 줄 번호 i 로 zt.loc[i, 열] 을 꺼내면 칸 하나입니다.
#
zt = (df[FEATURES] - normal[FEATURES].mean()) / normal[FEATURES].std()  # 열 이름끼리 짝지어 빼고 나눕니다
# 위 zt 줄은: ① normal[FEATURES].mean() 은 열마다 평균 하나(3칸) ② df[FEATURES] 220행 3열에서 열 이름이 같은 칸끼리 빼고
#   ③ 열마다 정상 표준편차로 나눕니다. 결과는 220행 3열 Z 표. zt.loc[i] 는 i번 줄의 Z 세 개, zt.loc[i, "rms"] 는 칸 하나입니다.

# TODO: 여기에 코드를 쓰세요

over = zt.abs() > 2.5
print("특징별 |Z| > 2.5 :", over.sum().to_dict())
is_any = over.any(axis=1)
print("종합 이상:", int(is_any.sum()), "| 맞춤", int((is_any & truth).sum()), "· 놓침", int((~is_any & truth).sum()),
      "· 헛맞춤", int((is_any & ~truth).sum()))
hidden = is_any & (zt["rms"].abs() <= 3)
print("숨은 이상 후보(rms 는 3칸 안):", int(hidden.sum()), "줄")
max_z = zt[hidden].abs().max(axis=1)
for i in max_z.nlargest(3).index:
    key = zt.loc[i].abs().idxmax()
    way = "위" if zt.loc[i, key] > 0 else "아래"
    print(f"{i}번: {NAMES[key]} 평소보다 {abs(zt.loc[i, key]):.1f}칸 {way} - 점검 권장 (label {df.loc[i, 'label']})")

# 해설: 임계값 2.5 로 낮추니 이상 40줄을 모두 잡았습니다(놓침 0). 대가는 헛맞춤 2 -> 6 입니다. 이 표에서는 꽤 좋은 거래입니다.
#       25 + 21 + 18 = 64 인데 종합은 46 입니다. 두세 특징에서 함께 넘은 줄을 OR 은 한 번만 셉니다.
#       숨은 이상 후보의 문장은 '세기' 가 아니라 '톤' · '거칠기' 로 나옵니다. 교안 [7] 의 문장 틀(대상 · 특징 · 정도 · 방향)에서 특징 칸을 계산으로 바꾼 것입니다.
#       문장 끝은 '고장' 이 아니라 '점검 권장' 입니다. |Z| 가 크다는 것은 '평소와 다름' 일 뿐입니다.
#       zt.loc[i] 는 줄 하나(Series), zt.loc[i, key] 는 칸 하나(숫자)입니다. 쉼표 앞이 줄, 뒤가 열.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    특징별 |Z| > 2.5 : {'rms': 25, 'spectral_centroid': 21, 'zero_crossing_rate': 18}
#    종합 이상: 46 | 맞춤 40 · 놓침 0 · 헛맞춤 6
#    숨은 이상 후보(rms 는 3칸 안): 23 줄
#    81번: 톤 평소보다 4.5칸 위 - 점검 권장 (label 1)
#    159번: 거칠기 평소보다 4.3칸 위 - 점검 권장 (label 1)
#    30번: 톤 평소보다 4.1칸 위 - 점검 권장 (label 1)
# ---------------------------------------------------------------------


# =====================================================================
# [18-5] (5/8) IsolationForest 첫 적용 - contamination 0.15 로
# =====================================================================
#  쓰는 도구 : X = df[FEATURES] · type(X).__name__ · IsolationForest(contamination=비율, random_state=SEED) · .fit(X) · .predict(X) · sorted(set(pred.tolist())) · (pred == -1).astype(int) · pd.crosstab(정답, 판정)
#
#  교안 [10] · [11] 은 contamination 0.18 (실제 이상 비율 40/220)로 했습니다. 현장에서는 이 비율을 모르니, 조금 작게 0.15 로 잡고 똑같이 해 봅니다.
#
#  주어진 것)  df · FEATURES · truth · SEED
#  할 일)
#    1. X 를 특징 세 열로 만들고, X 의 크기와 종류(type 이름)를 출력하세요. (type(값).__name__ = 자료형 이름을 글자로, 02 파일)
#    2. 모델을 만들어 fit · predict 하고, pred 에 든 값을 sorted(set(...)) 로 출력하세요.
#    3. pred 를 label 표기(이상 1 · 정상 0)로 바꿔 df["if_anom"] 열로 붙이고, 이상 개수를 출력하세요.
#    4. label(세로) x if_anom(가로) 교차표를 출력하고, 맞춤 · 놓침 · 헛맞춤을 한 줄로 출력하세요.
#    5. 일부러 거꾸로(pred == 1 을 이상으로) 바꾸면 이상 개수가 몇이 되는지 출력하세요.
#    -> 아래 화면처럼 9줄
#
#  ★ 0.15 면 이상이 몇 줄쯤 나올까요? 교안의 0.18(맞춤 26 · 헛맞춤 14)보다 맞춤과 헛맞춤이 각각 늘까요, 줄까요?
#
#  ── 힌트 ── 교안 18 파일 [10] · [11] 참고. X 는 열 이름 '목록' 으로 골라야 표(DataFrame)가 됩니다. predict 는 이상 -1 · 정상 1 이라 label 과 반대입니다.
#

# TODO: 여기에 코드를 쓰세요

X = df[FEATURES]
print("X 크기:", X.shape, "/ 종류:", type(X).__name__)
iso = IsolationForest(contamination=0.15, random_state=SEED)
iso.fit(X)
pred = iso.predict(X)
print("pred 에 든 값:", sorted(set(pred.tolist())))
df["if_anom"] = (pred == -1).astype(int)
print("이상 개수:", int(df["if_anom"].sum()))
print(pd.crosstab(df["label"], df["if_anom"]).to_string())
print("맞춤", int(((df["if_anom"] == 1) & truth).sum()), "· 놓침", int(((df["if_anom"] == 0) & truth).sum()),
      "· 헛맞춤", int(((df["if_anom"] == 1) & ~truth).sum()))
print("거꾸로 바꾸면 이상 개수:", int((pred == 1).astype(int).sum()))

# 해설: df[FEATURES] 는 열 이름 목록으로 골라서 표(DataFrame)입니다. df["rms"] 하나(Series)를 fit 에 넣으면 ValueError 가 납니다.
#       0.15 는 220 의 15%(33줄)를 이상으로 자릅니다. 0.18(40줄)보다 7줄 덜 골라서 맞춤 26 -> 23, 헛맞춤 14 -> 10 으로 둘 다 줄었습니다.
#       맞춤 23 은 rms 하나 Z-score 임계값 3(교안 [5])과 같은 수인데, 저쪽은 헛맞춤이 0 이었습니다. 이 표에서는 '모델이니까 낫다' 가 아닙니다.
#       거꾸로 바꾸면 187개. 에러가 안 나니, 바꾼 뒤 개수가 예상(약 33)과 맞는지 세는 것이 유일한 확인 방법입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    X 크기: (220, 3) / 종류: DataFrame
#    pred 에 든 값: [-1, 1]
#    이상 개수: 33
#    if_anom    0   1
#    label
#    0        170  10
#    1         17  23
#    맞춤 23 · 놓침 17 · 헛맞춤 10
#    거꾸로 바꾸면 이상 개수: 187
# ---------------------------------------------------------------------


# =====================================================================
# [18-6] (6/8) 점수로 Top 10 과 contamination 다이얼
# =====================================================================
#  쓰는 도구 : iso.score_samples(X) · iso.offset_ · iso.decision_function(X) · np.allclose(a, b) · df.nsmallest(10, "score") · for c in (…) · IsolationForest(contamination=c, random_state=SEED).fit(X) · np.array_equal(a, b) · f"{값:.3f}"
#
#  predict 는 -1/1 만 줍니다. 점수로 순위를 세우고, contamination 을 바꾸면 점수가 바뀌는지 '선만 옮기는지' 확인합니다.
#
#  주어진 것)  iso ([18-5] 와 같은 모델, contamination 0.15) · X · truth - 아래 두 줄
#  할 일)
#    1. df["score"] 열에 점수를 붙이고, 점수 범위와 경계값 offset_ 을 round(값, 3) 으로 출력하세요(끝자리 0 은 안 찍혀 -0.52 처럼 나옵니다).
#    2. decision_function 이 '점수 - offset_' 과 같은지 True/False 로 출력하세요.
#    3. 점수가 가장 작은 10줄 중 label 1 이 몇 줄인지, label 0 인 줄의 번호와 rms 를 출력하세요.
#    4. contamination 0.08 · 0.15 · 0.30 마다 잡은 줄 · 맞춤 · 놓침 · 헛맞춤 · 경계값(f"{값:.3f}" 로 끝자리 0 까지, 예 -0.520)과 "점수가 df["score"] 와 같은가" 를 한 줄씩 출력하세요.
#    -> 아래 화면처럼 6줄
#
#  ★ 0.30 으로 올리면 놓침이 0 이 될까요? 그때 헛맞춤은 몇 줄일까요? 다이얼을 바꾸면 경계값과 점수 중 무엇이 바뀔까요?
#
#  ── 힌트 ── 교안 18 파일 [12] · [13] 참고. score_samples 는 작을수록 이상이라 nsmallest 로 고릅니다. 모델을 한 줄로 만들려면 IsolationForest(...).fit(X).
#
X = df[FEATURES]
iso = IsolationForest(contamination=0.15, random_state=SEED).fit(X)

# TODO: 여기에 코드를 쓰세요

df["score"] = iso.score_samples(X)
print("점수 범위:", round(df["score"].min(), 3), "~", round(df["score"].max(), 3), "/ 경계값 offset_:", round(iso.offset_, 3))
print("decision_function = 점수 - offset_ :", bool(np.allclose(iso.decision_function(X), df["score"] - iso.offset_)))
top10 = df.nsmallest(10, "score")
quiet = top10[top10["label"] == 0]
print("Top 10 중 label 1:", int(top10["label"].sum()), "줄 / label 0 인 줄:", quiet.index.tolist(), "번, rms", quiet["rms"].tolist())
for c in (0.08, 0.15, 0.30):
    model = IsolationForest(contamination=c, random_state=SEED).fit(X)
    picked = model.predict(X) == -1
    same = bool(np.array_equal(model.score_samples(X), df["score"].to_numpy()))
    print(f"contamination {c:.2f} | 잡은 줄 {int(picked.sum())} · 맞춤 {int((picked & truth).sum())} · 놓침 {int((~picked & truth).sum())}"
          f" · 헛맞춤 {int((picked & ~truth).sum())} | 경계값 {model.offset_:.3f} | 점수 같나 {same}")

# 해설: Top 10 중 9줄이 이상이고, 남은 1줄이 교안 [12] 의 54번(rms 0.0144, 220줄 중 가장 작은 소리)입니다. 점수는 '드문 정도' 이지 고장 확률이 아닙니다.
#       top10["label"].sum() 은 값의 합인데 label 이 0/1 이라 곧 이상의 개수입니다. rms 같은 열에 sum 을 하면 개수가 아닙니다.
#       다이얼을 0.08 -> 0.15 -> 0.30 으로 올리면 경계값이 -0.552 -> -0.520 -> -0.469 로 올라가 더 많은 줄이 점수가 경계값보다 작은 쪽(이상)으로 들어옵니다.
#       0.30 이면 놓침 0 이지만 66줄을 골라 헛맞춤이 26 입니다. [18-4] 의 세 특징 Z(임계값 2.5)는 46줄로 놓침 0 · 헛맞춤 6 이었습니다.
#       세 번 모두 점수가 같습니다(True). 다이얼은 경계값만 옮깁니다. random_state 를 고정해서 같은 것입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    점수 범위: -0.678 ~ -0.372 / 경계값 offset_: -0.52
#    decision_function = 점수 - offset_ : True
#    Top 10 중 label 1: 9 줄 / label 0 인 줄: [54] 번, rms [0.0144]
#    contamination 0.08 | 잡은 줄 18 · 맞춤 13 · 놓침 27 · 헛맞춤 5 | 경계값 -0.552 | 점수 같나 True
#    contamination 0.15 | 잡은 줄 33 · 맞춤 23 · 놓침 17 · 헛맞춤 10 | 경계값 -0.520 | 점수 같나 True
#    contamination 0.30 | 잡은 줄 66 · 맞춤 40 · 놓침 0 · 헛맞춤 26 | 경계값 -0.469 | 점수 같나 True
# ---------------------------------------------------------------------


# =====================================================================
# [18-7] (7/8) 종합 - 같은 개수로 비교하고, 새 데이터 점검 목록 저장
# =====================================================================
#  쓰는 도구 : model.score_samples(결과는 넘파이 배열이라 nsmallest 가 없음 -> df 열로 붙이거나 pd.Series(점수, index=df.index) 로 감싼 뒤) · s.nsmallest(40).index · s.nlargest(40).index · df.loc[줄번호들, "label"].sum() · (표 - 표.mean()) / 표.std() · .abs().max(axis=1)
#             · model.predict(new[FEATURES]) · model.offset_ · .abs().idxmax(axis=1) · s.map(사전) · 표.to_csv(경로, encoding="utf-8-sig") · os.path.exists
#
#  교안 [10] 과 같은 모델(contamination 0.18)로 두 가지를 합니다. 먼저 '어느 방법이 더 맞히나' 를 같은 40개로 공정하게 비교하고,
#  그다음 label 없는 새 측정 40줄(new)을 판정해 정비팀에 넘길 점검 목록을 파일로 남깁니다.
#
#  주어진 것)  model (아래 한 줄, 220줄로 학습) · normal · new · NAMES · 저장 폴더
#  할 일)
#    1. 같은 40개 비교 - 220줄에서 아래 세 방법으로 '가장 이상한 40줄' 을 고르고, 각각 그중 label 1 이 몇 줄인지 한 줄로 출력하세요.
#       (가) IsolationForest 점수가 가장 작은 40줄
#       (나) 세 특징 Z 를 '전체 220줄' 평균 · 표준편차로 매기고, 줄마다 |Z| 최댓값이 가장 큰 40줄
#       (다) rms 하나의 Z 를 '전체 220줄' 기준으로 매기고, |Z| 가 가장 큰 40줄
#       (셋 다 fit · 기준에 label 을 안 넣습니다. 다만 고르는 개수 40 과 contamination 0.18 은 정답 개수에서 왔습니다. 현장에서는 이것도 모릅니다)
#    2. new 를 다시 fit 하지 말고 predict · score_samples 해서, 이상 개수 · 비율(%) 과 점수가 offset_ 보다 작은 줄 수를 출력하세요.
#    3. new 의 줄마다 '가장 많이 벗어난 특징' 을 정상 180줄(normal) 기준 |Z| 로 구해 우리말 이름(NAMES)으로 붙이세요.
#    4. new 에서 이상 줄만 점수 오름차순으로 모아 세 특징 · score · 판정글자("이상"/"정상") · 주요특징 열의 점검 목록을 만들고,
#       "../outputs/실습/18_점검목록.csv" 로 저장한 뒤 저장 여부 · 줄 수와 앞 3줄(score 소수 셋째)을 출력하세요.
#    -> 아래 화면처럼 7줄
#
#  ★ fit · 기준에 label 을 안 넣고 고른 40개라면 IsolationForest 와 세 특징 Z 중 누가 더 맞힐까요? new 의 점검 목록 1순위는 어느 특징 때문에 올라왔을까요?
#
#  ── 힌트 ── 교안 18 파일 [15] · [16] · [17] · [20] 참고. 개수를 맞춰야 공정한 비교입니다. 새 데이터에는 predict 만, 열은 학습 때와 같은 순서로.
#
model = IsolationForest(contamination=0.18, random_state=SEED).fit(df[FEATURES])
os.makedirs("../outputs/실습", exist_ok=True)  # 저장 폴더 (이미 있어도 OK)

# TODO: 여기에 코드를 쓰세요

s = pd.Series(model.score_samples(df[FEATURES]), index=df.index)
all_z = ((df[FEATURES] - df[FEATURES].mean()) / df[FEATURES].std()).abs().max(axis=1)
rms_z = ((df["rms"] - df["rms"].mean()) / df["rms"].std()).abs()
print("같은 40개 중 label 1 - IsolationForest:", int(df.loc[s.nsmallest(40).index, "label"].sum()),
      "/ 세 특징 Z:", int(df.loc[all_z.nlargest(40).index, "label"].sum()),
      "/ rms 하나 Z:", int(df.loc[rms_z.nlargest(40).index, "label"].sum()))
new = new.copy()
new["anomaly"] = (model.predict(new[FEATURES]) == -1).astype(int)
new["score"] = model.score_samples(new[FEATURES])
k = int(new["anomaly"].sum())
print("new 이상:", k, "/", len(new), "->", round(k / len(new) * 100, 1), "% / 점수 < offset_ :", int((new["score"] < model.offset_).sum()))
new_z = (new[FEATURES] - normal[FEATURES].mean()) / normal[FEATURES].std()
new["판정글자"] = new["anomaly"].map({1: "이상", 0: "정상"})
new["주요특징"] = new_z.abs().idxmax(axis=1).map(NAMES)
check = new[new["anomaly"] == 1].sort_values("score")[FEATURES + ["score", "판정글자", "주요특징"]]
path = "../outputs/실습/18_점검목록.csv"
check.to_csv(path, index_label="new줄번호", encoding="utf-8-sig")
print("저장됨:", os.path.exists(path), "/", len(check), "줄")
print(check.head(3).round({"score": 3}).to_string())

# 해설: fit · 기준에 label 을 안 넣은 세 방법을 같은 40개로 견주면 세 특징 Z 32 · IsolationForest 26 · rms 하나 Z 24 입니다.
#       교안 [16] 의 결론(같은 40개면 이 표에서는 세 특징 Z 가 더 맞힌다)이 기준을 '전체 220줄' 로 바꿔도 그대로입니다.
#       all_z 줄은 안쪽부터: ① 세 열에서 각 열의 전체 평균을 빼고 ② 열마다 표준편차로 나눠 Z 표 ③ .abs() ④ .max(axis=1) 줄마다 가장 큰 |Z|.
#       df.loc[s.nsmallest(40).index, "label"].sum() 은 ① 점수 작은 40줄 ② 그 줄 번호 ③ 그 줄들의 label ④ 1 의 개수(= 맞춘 수).
#       새 데이터 이상 비율이 18% 가 아니라 20.0% 인 것은 학습 때 정한 점수 선(offset_)을 그대로 쓰기 때문입니다(교안 [15]).
#       new 를 다시 fit 하면 새 40줄에 맞춰 선이 바뀌어, 어제와 오늘의 판정을 비교할 수 없게 됩니다.
#       주요특징은 학습 데이터의 정상 기준으로 계산했습니다. new 자신의 평균으로 계산하면 새 데이터의 이상이 기준을 끌고 갑니다(교안 [3]).
#       index_label="new줄번호" 는 줄 번호 열에 이름을 붙여 저장합니다. 점검 목록에서 '몇 번째 측정인지' 를 찾을 수 있게 남깁니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    같은 40개 중 label 1 - IsolationForest: 26 / 세 특징 Z: 32 / rms 하나 Z: 24
#    new 이상: 8 / 40 -> 20.0 % / 점수 < offset_ : 8
#    저장됨: True / 8 줄
#           rms  spectral_centroid  zero_crossing_rate  score 판정글자     주요특징
#    13  0.1285             2974.6              0.1216 -0.634   이상  세기(rms)
#    31  0.0629             3028.4              0.1203 -0.573   이상        톤
#    6   0.1229             2668.5              0.0964 -0.558   이상  세기(rms)
# ---------------------------------------------------------------------


# =====================================================================
# [18-8] (8/8) 다른 표에서 - 이상은 고장이 아니다 (공작기계 ai4i)
# =====================================================================
#  쓰는 도구 : mc.select_dtypes("number").columns(select_dtypes("number") = 숫자 열만 고르기) · [c for c in 목록 if c not in 뺄것] · mc.iloc[:600] · IsolationForest(...).fit(train[F]) · model.predict(test[F]) · model.score_samples · model.offset_
#             · (표 - 평균) / 표준편차 · .abs().max(axis=1) · s.nsmallest(k).index · s.nlargest(k).index · 표.copy()
#
#  공작기계 표(mc, 800줄)는 소리 표와 달리 '고장여부' 가 정답입니다. 같은 이상탐지 흐름을 그대로 돌려, 이상탐지가 고장을 찾아 주는지 봅니다.
#  앞 600줄로 한 번 학습하고, 뒤 200줄(test)을 '새로 들어온 측정' 으로 보고 판정만 합니다. 고장여부는 채점과 Z 기준 줄 고르기에만 씁니다(IsolationForest 에는 안 넣음).
#
#  주어진 것)  mc · SEED
#  할 일)
#    1. 숫자 열 중 UID(줄 번호표)와 고장여부(정답)를 뺀 특징 목록 F 를 만들어 출력하세요.
#       그리고 UID 까지 넣어 학습하면 앞 600줄의 판정이 몇 줄 달라지는지 출력하세요. (contamination=0.06 · random_state=SEED 로 두 모델)
#    2. train = 앞 600줄, test = 뒤 200줄로 나누고, train[F] 로만 fit 한 모델(contamination=0.06)로 train 의 이상 개수를 출력하세요.
#    3. test 에 predict 와 score_samples 를 해서 이상 개수 · 비율(%) 과, 점수가 offset_ 보다 작은 줄 수를 출력하세요. (test 로 다시 fit 하지 않기)
#    4. 같은 개수 비교: k = test 의 이상 개수. test 에서 (가) 점수가 가장 작은 k줄 (나) Z 가 가장 큰 k줄 중 실제 고장 수를 출력하세요.
#       Z 는 train 의 정상 줄(고장여부 0) 평균 · 표준편차로 F 다섯 열에 매기고, 줄마다 |Z| 의 최댓값으로 순위를 매깁니다. test 의 실제 고장 총수도 같이.
#    5. test 의 실제 고장 줄 중 다섯 특징 모두 |Z| 3 이하인 줄이 몇 줄인지 출력하세요.
#    -> 아래 화면처럼 6줄
#
#  ★ test 에서 이상으로 잡힌 줄 중 실제 고장은 몇 줄일까요? 이상탐지로 고장을 찾을 수 있다고 할 수 있을까요?
#
#  ── 힌트 ── 교안 18 파일 [15] · [16] · [21] 의 ⑥ 참고. 학습은 train 으로 한 번, test 에는 predict 만. 개수를 맞춰야 공정한 비교입니다.
#             UID 는 숫자지만 '측정값' 이 아니라 번호표라서 특징이 아닙니다.
#

# TODO: 여기에 코드를 쓰세요

F = [c for c in mc.select_dtypes("number").columns if c not in ("UID", "고장여부")]
print("특징:", F)
train, test = mc.iloc[:600], mc.iloc[600:].copy()
p_good = IsolationForest(contamination=0.06, random_state=SEED).fit(train[F]).predict(train[F])
p_uid = IsolationForest(contamination=0.06, random_state=SEED).fit(train[F + ["UID"]]).predict(train[F + ["UID"]])
print("UID 까지 넣으면 판정이 달라지는 줄:", int((p_good != p_uid).sum()), "/", len(train))
m = IsolationForest(contamination=0.06, random_state=SEED).fit(train[F])
print("train 이상:", int((m.predict(train[F]) == -1).sum()), "/", len(train))
test["anomaly"] = (m.predict(test[F]) == -1).astype(int)
test["score"] = m.score_samples(test[F])
k = int(test["anomaly"].sum())
print("test 이상:", k, "/", len(test), "->", round(k / len(test) * 100, 1), "% / 점수 < offset_ :", int((test["score"] < m.offset_).sum()))
ok = train[train["고장여부"] == 0]
z_abs = ((test[F] - ok[F].mean()) / ok[F].std()).abs()
max_z = z_abs.max(axis=1)
print("같은", k, "줄 중 실제 고장 - IsolationForest:", int(test.loc[test["score"].nsmallest(k).index, "고장여부"].sum()),
      "/ Z(train 정상 기준):", int(test.loc[max_z.nlargest(k).index, "고장여부"].sum()),
      "/ test 의 실제 고장 총수:", int(test["고장여부"].sum()))
fail = test["고장여부"] == 1
print("실제 고장", int(fail.sum()), "줄 중 다섯 특징 모두 |Z| 3 이하:", int((max_z[fail] <= 3).sum()), "줄")

# 해설: UID 는 1~800 번호표라 숫자 열이지만 특징이 아닙니다. 넣으면 '번호가 끝쪽인 줄' 도 드물다고 보고 600줄 중 18줄의 판정이 바뀝니다.
#       select_dtypes 로 숫자 열을 고른 뒤 역할(번호표 · 정답)로 한 번 더 거르는 것이 특징 고르기의 순서입니다.
#       F 줄은 왼쪽부터: ① mc.select_dtypes("number").columns 숫자 열 이름들 ② for c in 그 이름들 ③ if c not in (뺄 이름) 인 것만 ④ [ ] 로 목록.
#       test 의 실제 고장 16줄 중 IsolationForest 가 잡은 것은 1줄, 같은 13줄을 고른 Z 도 1줄입니다. 고장 16줄 중 15줄은 다섯 특징 모두 |Z| 3 안쪽입니다.
#       소리 표([18-5])에서는 이상 40줄 중 23줄을 맞혔는데, 이 표에서는 거의 못 맞힙니다. 소리 표의 '이상' 은 평소와 다른 소리였고,
#       이 표의 '고장' 은 하나하나는 평범한 값들의 조합에서 납니다. 이상탐지는 '평소와 다름' 을 찾지 고장을 찾지 않습니다(교안 [21] ⑥).
#       고장을 맞히려면 정답을 넣어 학습하는 지도학습(교안 19)이 필요합니다.
#       test = mc.iloc[600:].copy() 는 잘라 온 표에 열을 붙이기 전에 따로 떼어 내, 원본 mc 를 건드리지 않게 하는 습관입니다(07 파일의 .copy()).


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
#    특징: ['공기온도_K', '공정온도_K', '회전속도_rpm', '토크_Nm', '공구마모_min']
#    UID 까지 넣으면 판정이 달라지는 줄: 18 / 600
#    train 이상: 36 / 600
#    test 이상: 13 / 200 -> 6.5 % / 점수 < offset_ : 13
#    같은 13 줄 중 실제 고장 - IsolationForest: 1 / Z(train 정상 기준): 1 / test 의 실제 고장 총수: 16
#    실제 고장 16 줄 중 다섯 특징 모두 |Z| 3 이하: 15 줄
# ---------------------------------------------------------------------
