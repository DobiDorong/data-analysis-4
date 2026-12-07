# =====================================================================
#  17 머신러닝 최소 개념과 Z-score 실습 8문제 -- 기준선 정확도부터 경보 시점까지  (정답)
# =====================================================================
#  푸는 법)
#   1. 정답 파일입니다. 먼저 문제 파일을 직접 풀어 본 뒤에 비교용으로 보세요.
#        맥      python3 실습/정답/17_머신러닝_최소개념과_Zscore_정답.py
#        윈도우  python 실습\정답\17_머신러닝_최소개념과_Zscore_정답.py
#   2. 「이렇게 나오면 맞습니다」 칸과 글자 하나까지 같으면 맞습니다.
#      칸 안의 ( ) 줄은 설명입니다. 화면에는 안 나옵니다.
#   3. 변수 이름은 직접 지으세요. ★ 는 돌리기 전에 답부터 적어 보라는 뜻입니다.
#   4. 함수 이름이 기억 안 나도 괜찮습니다. 문제마다 「쓰는 도구」 칸에 쓰는 모양을 적어 뒀고,
#      「힌트」 에 교안 17 파일(17_머신러닝_최소개념과_Zscore.py)의 어느 섹션을 보면 되는지 적어 뒀습니다.
#   5. [17-1]~[17-7] 은 교안 17 과 같은 표 두 개를 씁니다. 소리 표(25_mimii_features.csv)와 엔진 표(25_cmapss_sample.csv).
#      교안과 다른 열·다른 기준으로 같은 방법을 따라 합니다. [17-7] 은 파일을 저장합니다(outputs/실습/ 아래).
#      [17-8] 만 다른 데이터(19_ai4i_샘플.csv)를 씁니다. 두 표는 정상과 이상이 완전히 떨어져 있어서,
#      진짜 모델이 기준선보다 못하거나 학습 데이터를 외워 버리는 모습은 이 두 표로는 볼 수 없기 때문입니다.
#   6. scikit-learn 이 필요합니다(교안 17 과 같음). 없으면 터미널에서 pip install scikit-learn (맥은 pip3).
#      숫자는 scikit-learn 1.9.1 · pandas 3.1.0 에서 나온 것입니다.
# =====================================================================

import os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 두 줄은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 아래처럼 파일 이름만 적어도 읽힙니다.

import pandas as pd
from sklearn.dummy import DummyClassifier  # 아무것도 안 배우는 모델 (교안 [5])
from sklearn.metrics import accuracy_score  # 정확도 재기 (교안 [5])
from sklearn.model_selection import train_test_split  # 학습용·테스트용 나누기 (교안 [7])
from sklearn.tree import DecisionTreeClassifier  # 결정나무 (교안 [2])

# 문제에 쓸 표 세 개를 미리 읽어 뒀습니다. 세 표 모두 읽은 그대로입니다.
sound = pd.read_csv("25_mimii_features.csv", encoding="utf-8-sig")  # 소리 표 104행 4열 (label 0/1, 교안 17)
engine = pd.read_csv("25_cmapss_sample.csv", encoding="utf-8-sig")  # 엔진 표 40행 5열 (failure_soon 0/1, 교안 17)
ai = pd.read_csv("19_ai4i_샘플.csv", encoding="utf-8-sig")  # 설비 800행 8열 (고장여부 0/1, [17-8] 에서만)
# 위 읽기 세 줄과 import 들도 써 뒀습니다.

FEATURES = ["rms", "spectral_centroid", "zero_crossing_rate"]  # 소리 표의 피처 세 개 (교안과 같음)
LABEL = "label"  # 소리 표의 라벨(정답) 열
TARGET = "failure_soon"  # 엔진 표의 라벨(정답) 열
SEED = 0  # 무작위 고정값. random_state 에 넣습니다 (교안 맨 위 SEED 와 같은 값)


# =====================================================================
# [17-1] (1/8) 정답이 몇 대 몇인가 - 불균형과 기준선
# =====================================================================
#  쓰는 도구 : for 이름, 표, 열 in (...) · df.shape · s.value_counts().to_dict() · s.mean() · (s == 0).sum() · len(df) · round(값, 1)
#
#  머신러닝을 시작하기 전에 표의 크기와 "정답이 몇 대 몇인가" 부터 셉니다. 이 숫자가 뒤에 나올 모든 점수의 바닥이 됩니다.
#
#  주어진 것)  sound · engine · LABEL · TARGET
#  할 일)
#    1. 두 표를 for 로 한 번에 도세요. 표마다 아래 세 줄을 출력합니다.
#    2. 첫 줄: 표 이름과 크기(shape)
#    3. 둘째 줄: 라벨 열의 값별 줄 수(사전 모양)와 1 의 비율(%, 소수 첫째). 0/1 열이라 mean x 100 입니다.
#    4. 셋째 줄: "전부 정상(0)" 이라고만 답했을 때의 정확도를 손으로: 정상 줄 수 / 전체 줄 수 = %
#    -> 아래 화면처럼 6줄
#
#  ★ 두 표 중 '전부 정상' 정확도가 더 높은 쪽은 어디일까요? 이상이 더 드문 표일까요, 덜 드문 표일까요?
#
#  ── 힌트 ── 교안 17 파일 [1] · [5](다) 참고. 0/1 열은 다 더하면 1 의 개수, 줄 수로 나누면(mean) 1 의 비율입니다.
#

# TODO: 여기에 코드를 쓰세요

for name, table, col in (("소리 표", sound, LABEL), ("엔진 표", engine, TARGET)):
    print(name, "크기:", table.shape)
    print("  ", col, "값별 줄 수:", table[col].value_counts().to_dict(),
          " 1 의 비율:", round(float(table[col].mean()) * 100, 1), "%")
    normal_n = int((table[col] == 0).sum())
    print("   '전부 정상' 정확도:", normal_n, "/", len(table), "=",
          round(normal_n / len(table) * 100, 1), "%")

# 해설: 0/1 열은 다 더하면 1 의 개수, 줄 수로 나누면(mean) 1 의 비율입니다(교안 [1]).
#       '전부 정상' 정확도는 계산할 것도 없이 '많은 쪽 비율' 입니다. 소리 표 92.3%, 엔진 표 80.0%.
#       이상이 더 드문 소리 표(7.7%)가 기준선이 더 높습니다. 드물수록 아무것도 안 하고도 정확도가 높게 나옵니다.
#       이 두 숫자가 앞으로 두 표에서 나올 정확도의 바닥(기준선)입니다. 모델 점수를 들으면 이 숫자부터 떠올리세요.
#       자주 하는 실수: 크기와 비율을 '결과에 영향 없는 단계' 라고 건너뛰는 것. 이 숫자가 없으면 뒤의 점수를 읽을 수 없습니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    소리 표 크기: (104, 4)
#       label 값별 줄 수: {0: 96, 1: 8}  1 의 비율: 7.7 %
#       '전부 정상' 정확도: 96 / 104 = 92.3 %
#    엔진 표 크기: (40, 5)
#       failure_soon 값별 줄 수: {0: 32, 1: 8}  1 의 비율: 20.0 %
#       '전부 정상' 정확도: 32 / 40 = 80.0 %


# =====================================================================
# [17-2] (2/8) 엔진 표의 피처·라벨 가르기와 누수 검산
# =====================================================================
#  쓰는 도구 : df.nunique().to_dict() · df.corr(numeric_only=True)[열].round(3).to_dict() · df.loc[조건, "열"].max() · .min() · ((조건).astype(int) == 열).all() · df[열 목록] · df["열"] · df[["열"]] · .shape · list(X.columns) · "열" in X.columns
#
#  엔진 표의 열 다섯 개(unit_id · cycle · sensor_2 · RUL · failure_soon)를 피처·라벨·버릴 열로 가릅니다.
#  교안 [6](마) 는 "RUL 이 7 이하면 1" 이라는 선을 알려 주고 검산했습니다. 여기서는 그 7 을 코드로 직접 찾아냅니다.
#
#  주어진 것)  engine · TARGET
#  할 일)
#    1. 열마다 서로 다른 값이 몇 종류인지(nunique) 사전 모양으로 출력하세요.
#    2. 열마다 failure_soon 과의 상관을 소수 셋째 자리까지 사전 모양으로 출력하세요.
#    3. failure_soon 이 1 인 줄의 RUL 최댓값과, 0 인 줄의 RUL 최솟값을 출력하세요.
#    4. 3 에서 찾은 최댓값을 cut 이라는 변수에 담고, "(RUL <= cut) 을 0/1 로 바꾼 것이 failure_soon 과 모든 줄에서 같은가" 를 True/False 로 출력하세요.
#    5. 피처 cycle · sensor_2 로 X_engine 을, failure_soon 으로 y_engine 을 만드세요. X 열 이름과 "RUL 이 X 에 들어 있나" 를 한 줄로 출력하세요.
#    6. X 크기와 y 크기, 그리고 한 겹 engine["sensor_2"] 와 두 겹 engine[["sensor_2"]] 의 크기를 한 줄로 출력하세요.
#    -> 아래 화면처럼 6줄
#
#  ★ RUL 과 failure_soon 의 상관은 1.000 에 가까울까요? '상관 1.000 이면 누수' 라는 기준으로 RUL 을 잡을 수 있을까요?
#
#  ── 힌트 ── 교안 17 파일 [3] · [6](마) · [9] 참고. 값이 한 종류뿐인 열은 상관을 계산할 수 없어 nan 으로 나옵니다.
#            대괄호 안이 글자 하나면 Series(1차원), 리스트면 DataFrame(2차원)입니다. 사이킷런의 X 는 늘 2차원.
#

# TODO: 여기에 코드를 쓰세요

print("열별 종류 수:", engine.nunique().to_dict())
print("failure_soon 과의 상관:", engine.corr(numeric_only=True)[TARGET].round(3).to_dict())
cut = int(engine.loc[engine[TARGET] == 1, "RUL"].max())
print("1 인 줄의 RUL 최댓값:", cut, " 0 인 줄의 RUL 최솟값:", int(engine.loc[engine[TARGET] == 0, "RUL"].min()))
print("'RUL 이", cut, "이하면 1' 과 모든 줄이 같은가:", bool(((engine["RUL"] <= cut).astype(int) == engine[TARGET]).all()))
X_engine = engine[["cycle", "sensor_2"]]
y_engine = engine[TARGET]
print("X 열 이름:", list(X_engine.columns), " RUL 이 X 에 있나:", "RUL" in X_engine.columns)
print("X 크기:", X_engine.shape, " y 크기:", y_engine.shape,
      " 한 겹:", engine["sensor_2"].shape, " 두 겹:", engine[["sensor_2"]].shape)

# 해설: unit_id 는 40줄이 전부 1 이라 종류 1, 상관은 nan 입니다(오르내림이 없어 계산이 안 됨). 쓸모없는 열입니다.
#       고장 임박(1) 줄의 RUL 은 7 까지, 정상(0) 줄은 8 부터라 7 과 8 사이에 선이 있습니다. 그 선 'RUL 7 이하' 가 40줄 전부에서 맞습니다(True).
#       그런데 RUL 의 상관은 -0.693 이라 '상관 1.000' 기준에는 걸리지 않습니다. 상관은 직선 관계만 재기 때문입니다(교안 [9]).
#       그래서 누수는 숫자보다 "이 값을 현장에서 라벨보다 먼저 아나?" 로 잡습니다. RUL 은 고장이 나야 알 수 있어 피처가 아닙니다.
#       자주 하는 실수: 괄호 안 숫자 개수를 안 보는 것. (40,) 은 1차원 줄, (40, 1) 은 2차원 표입니다. 사이킷런 X 에는 두 겹을 줍니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    열별 종류 수: {'unit_id': 1, 'cycle': 40, 'sensor_2': 38, 'RUL': 40, 'failure_soon': 2}
#    failure_soon 과의 상관: {'unit_id': nan, 'cycle': 0.693, 'sensor_2': 0.878, 'RUL': -0.693, 'failure_soon': 1.0}
#    1 인 줄의 RUL 최댓값: 7  0 인 줄의 RUL 최솟값: 8
#    'RUL 이 7 이하면 1' 과 모든 줄이 같은가: True
#    X 열 이름: ['cycle', 'sensor_2']  RUL 이 X 에 있나: False
#    X 크기: (40, 2)  y 크기: (40,)  한 겹: (40,)  두 겹: (40, 1)


# =====================================================================
# [17-3] (3/8) 아무것도 안 배우는 모델 - 두 표의 기준선
# =====================================================================
#  쓰는 도구 : DummyClassifier(strategy="most_frequent") · DummyClassifier(strategy="constant", constant=1) · .fit(X, y) · .predict(X) · accuracy_score(정답, 예측) · sorted(set(예측.tolist())) · ((예측 == 1) & (y == 1)).sum()
#
#  "이상 탐지 정확도 92%" 라는 보고를 받았습니다. 그 숫자가 대단한지 보려면, 피처를 하나도 안 보는 모델의 점수부터 재야 합니다.
#
#  주어진 것)  sound · FEATURES · LABEL · X_engine · y_engine ([17-2] 에서 만든 것)
#  할 일)
#    1. 소리 표의 X(FEATURES 세 열)와 y(label)를 만드세요.
#    2. 소리 표에 most_frequent 모델을 fit · predict 하고, 내놓은 답의 종류 · 정확도(%) · 이상 8줄 중 맞힌 줄을 한 줄로 출력하세요.
#    3. 소리 표에 constant=1 (무조건 이상이라고 찍기) 모델로 같은 것을 출력하고, 헛맞춤(실제 정상인데 1 이라 한 줄) 수도 붙이세요.
#    4. 엔진 표(X_engine · y_engine)에 most_frequent 모델로 같은 것을 출력하세요.
#    -> 아래 화면처럼 3줄
#
#  ★ most_frequent 모델의 두 정확도는 [17-1] 의 어느 숫자와 같을까요? constant=1 모델의 정확도는 몇 % 일까요?
#
#  ── 힌트 ── 교안 17 파일 [5] 참고. accuracy_score 에는 (정답, 예측) 순서로 넣습니다. predict 결과는 넘파이 배열이라 .tolist() 로 바꿔 set 에 넣습니다.
#

# TODO: 여기에 코드를 쓰세요

X_sound = sound[FEATURES]
y_sound = sound[LABEL]
lazy = DummyClassifier(strategy="most_frequent").fit(X_sound, y_sound)
guess = lazy.predict(X_sound)
print("소리 most_frequent  답 종류", sorted(set(guess.tolist())),
      " 정확도", round(accuracy_score(y_sound, guess) * 100, 1), "%",
      " 이상 맞힘", int(((guess == 1) & (y_sound == 1)).sum()), "줄")
always = DummyClassifier(strategy="constant", constant=1).fit(X_sound, y_sound)
guess = always.predict(X_sound)
print("소리 constant=1     답 종류", sorted(set(guess.tolist())),
      " 정확도", round(accuracy_score(y_sound, guess) * 100, 1), "%",
      " 이상 맞힘", int(((guess == 1) & (y_sound == 1)).sum()), "줄",
      " 헛맞춤", int(((guess == 1) & (y_sound == 0)).sum()), "줄")
lazy_e = DummyClassifier(strategy="most_frequent").fit(X_engine, y_engine)
guess = lazy_e.predict(X_engine)
print("엔진 most_frequent  답 종류", sorted(set(guess.tolist())),
      " 정확도", round(accuracy_score(y_engine, guess) * 100, 1), "%",
      " 고장 맞힘", int(((guess == 1) & (y_engine == 1)).sum()), "줄")

# 해설: most_frequent 는 많은 쪽(0)만 찍어서 정확도가 [17-1] 의 '전부 정상' 92.3% · 80.0% 와 똑같습니다. 이상은 0줄 맞혔습니다.
#       constant=1 은 이상 8줄을 다 맞히지만 정상 96줄을 전부 이상이라고 해서 정확도 7.7% 입니다(100 - 92.3).
#       세 모델 모두 피처를 전혀 안 봅니다. "92%" 라는 보고는 이 기준선 92.3% 보다 높은지, 이상을 몇 줄 잡았는지로 읽어야 합니다.
#       교안 [5] '직접 해 볼 것' 에서 strategy 를 바꿔 본 것을 코드로 남긴 문제입니다.
#       자주 하는 실수: 정확도 하나만 적는 것. 이상을 몇 줄 맞혔는지(맞춤)를 같이 적어야 속지 않습니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    소리 most_frequent  답 종류 [0]  정확도 92.3 %  이상 맞힘 0 줄
#    소리 constant=1     답 종류 [1]  정확도 7.7 %  이상 맞힘 8 줄  헛맞춤 96 줄
#    엔진 most_frequent  답 종류 [0]  정확도 80.0 %  고장 맞힘 0 줄


# =====================================================================
# [17-4] (4/8) 학습용·테스트용으로 나누기 - 피처 하나로 나무 한 그루
# =====================================================================
#  쓰는 도구 : sound[["열"]] · train_test_split(X, y, test_size=0.25, random_state=SEED, stratify=y) · DecisionTreeClassifier(max_depth=1, random_state=SEED) · 나무.tree_.threshold[0] · accuracy_score · s.value_counts().to_dict() · [식 for rs in (...)]
#
#  교안 [7] 은 피처 세 개로 나눠 채점했습니다. 이번에는 zero_crossing_rate 한 열만 써서 나무가 어디에 선을 긋는지 보고,
#  stratify 를 빼면 테스트 쪽 이상 줄 수가 어떻게 흔들리는지도 셉니다.
#
#  주어진 것)  sound · LABEL · SEED
#  할 일)
#    1. X 는 zero_crossing_rate 한 열(두 겹), y 는 label 로 만들고, test_size=0.25 · random_state=SEED · stratify=y 로 나누세요.
#    2. X학습·X테스트 크기, y학습·y테스트 값별 줄 수를 출력하세요.
#    3. 깊이 1 나무를 학습용으로만 fit 하세요. 나무가 고른 경계(소수 넷째)와, 정상 줄의 최댓값 · 이상 줄의 최솟값을 한 줄로 출력하세요.
#    4. 학습 점수와 테스트 점수(정확도 %)를 한 줄로 출력하세요.
#    5. stratify 를 빼고 random_state 만 5 · 6 · 7 · 8 로 바꿔 나눴을 때, 테스트 쪽 이상 줄 수를 리스트로 출력하세요.
#    -> 아래 화면처럼 5줄
#
#  ★ 나무가 고른 경계는 정상 최댓값과 이상 최솟값 사이 어디쯤일까요? stratify 를 빼면 테스트에 이상이 0줄 들어가는 경우도 있을까요?
#
#  ── 힌트 ── 교안 17 파일 [2] · [7] 참고. 돌려받는 순서는 (X학습, X테스트, y학습, y테스트). 안 쓸 몫은 _ 로 받습니다.
#            경계값은 export_text 대신 나무.tree_.threshold[0] 으로 꺼냅니다(fit 한 뒤에만 있음).
#

# TODO: 여기에 코드를 쓰세요

X_one = sound[["zero_crossing_rate"]]
y_sound = sound[LABEL]
X_train, X_test, y_train, y_test = train_test_split(
    X_one, y_sound, test_size=0.25, random_state=SEED, stratify=y_sound)
print("X_train:", X_train.shape, " X_test:", X_test.shape)
print("y_train:", y_train.value_counts().to_dict(), " y_test:", y_test.value_counts().to_dict())
tree = DecisionTreeClassifier(max_depth=1, random_state=SEED).fit(X_train, y_train)
print("나무 경계:", round(float(tree.tree_.threshold[0]), 4),
      " 정상 최댓값:", sound.loc[y_sound == 0, "zero_crossing_rate"].max(),
      " 이상 최솟값:", sound.loc[y_sound == 1, "zero_crossing_rate"].min())
print("학습 점수:", round(accuracy_score(y_train, tree.predict(X_train)) * 100, 1), "%",
      " 테스트 점수:", round(accuracy_score(y_test, tree.predict(X_test)) * 100, 1), "%")
counts = []
for rs in (5, 6, 7, 8):
    _, _, _, y_t = train_test_split(X_one, y_sound, test_size=0.25, random_state=rs)
    counts.append(int((y_t == 1).sum()))
print("stratify 없이 random_state 5·6·7·8 의 테스트 이상:", counts)

# 해설: 104 x 0.25 = 26줄이 테스트로 빠지고, 이상 8줄은 stratify 덕분에 6 대 2 로 비율대로 나뉩니다.
#       나무의 경계는 정상 최댓값과 이상 최솟값의 한가운데 근처입니다. 교안 [2] 의 0.2717 이 (0.1509 + 0.3925) / 2 였던 것과 같은 방식인데,
#         여기서는 학습용 78줄만 봤으므로 '학습용 안에서' 정상 맨 위 값과 이상 맨 아래 값의 가운데입니다.
#       두 점수가 다 100% 인 것은 이 열에서도 정상과 이상이 떨어져 있어서입니다. 실력이 아니라 '쉬운 문제' 라는 뜻입니다(교안 [7]).
#       stratify 를 빼면 테스트 이상이 random_state 마다 달라지고, 0줄이 되면 이상을 잡는지 아예 채점할 수 없습니다.
#       자주 하는 실수: 피처 하나를 sound["zero_crossing_rate"] 한 겹으로 주는 것. fit 에서 ValueError: Expected a 2-dimensional container.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    X_train: (78, 1)  X_test: (26, 1)
#    y_train: {0: 72, 1: 6}  y_test: {0: 24, 1: 2}
#    나무 경계: 0.1526  정상 최댓값: 0.1074  이상 최솟값: 0.1978
#    학습 점수: 100.0 %  테스트 점수: 100.0 %
#    stratify 없이 random_state 5·6·7·8 의 테스트 이상: [3, 2, 2, 0]


# =====================================================================
# [17-5] (5/8) 정상 기준 Z-score 와 임계값 채점표 - spectral_centroid
# =====================================================================
#  쓰는 도구 : truth = sound[LABEL] == 1 · sound.loc[~truth, "열"].mean() · .std() · ((s - 평균) / 표준편차).abs() · for cut in CUTS · (p & truth).sum() · (~p & truth).sum() · (p & ~truth).sum() · (p == truth).mean() * 100 · str(값).rjust(n)
#
#  교안 [17]~[19] 는 rms 에 Z-score 를 걸었습니다. 같은 일을 spectral_centroid(소리의 높낮이)에 합니다.
#  기준은 교안 [4] 처럼 정상 96줄로 세우고, 임계값을 2 ~ 5 로 바꿔 가며 채점표를 만듭니다.
#
#  주어진 것)  sound · LABEL · COL = "spectral_centroid" · CUTS (아래 코드)
#  할 일)
#    1. truth = (label 이 1 인가) 참거짓 줄을 만드세요.
#    2. 정상 줄만으로 COL 의 평균·표준편차(소수 넷째)를 구해 출력하세요.
#    3. 104줄 전부의 |Z| 를 sound["z_centroid"] 열로 붙이고, 그 범위(최솟값 ~ 최댓값, 소수 둘째)를 출력하세요.
#    4. 머리글 한 줄을 찍고, CUTS 의 임계값마다 잡음 · 맞춤 · 놓침 · 헛맞춤 · 정확도(%) 를 한 줄씩 출력하세요.
#       정확도 = 판정과 정답이 같은 줄의 비율입니다. 마지막 줄에 '전부 정상' 기준선을 같은 모양으로 찍으세요.
#    5. 임계값 2 의 헛맞춤 줄 중 정상 평균보다 높은 줄 / 낮은 줄 수를 출력하세요. (|Z| 는 부호가 없으니 원래 COL 값으로 비교)
#    -> 아래 화면처럼 10줄
#
#  ★ 임계값 2 에서 헛맞춤은 몇 줄쯤 생길까요? 그 줄들은 전부 소리가 '높은' 쪽일까요?
#
#  ── 힌트 ── 교안 17 파일 [4] · [17] · [18] · [19] 참고. 맞춤 = 판정 & 정답, 놓침 = ~판정 & 정답, 헛맞춤 = 판정 & ~정답. 조건마다 괄호.
#            picked 와 truth 가 둘 다 참거짓 줄이라 (picked == truth) 가 '맞게 판정한 줄' 입니다. 칸 맞추기는 str(값).rjust(6).
#
COL = "spectral_centroid"  # 판정할 열
CUTS = (2, 2.5, 3, 4, 5)  # 시험해 볼 임계값

# TODO: 여기에 코드를 쓰세요

truth = sound[LABEL] == 1
center = float(sound.loc[~truth, COL].mean())
spread = float(sound.loc[~truth, COL].std())
print("정상", int((~truth).sum()), "줄 기준  평균", round(center, 4), "· 표준편차", round(spread, 4))
sound["z_centroid"] = ((sound[COL] - center) / spread).abs()
print("|Z| 범위:", round(float(sound["z_centroid"].min()), 2), "~", round(float(sound["z_centroid"].max()), 2))
print("임계값  잡음  맞춤  놓침  헛맞춤   정확도")
for cut in CUTS:
    picked = sound["z_centroid"] > cut
    acc = float((picked == truth).mean()) * 100
    print(str(cut).rjust(6), str(int(picked.sum())).rjust(5),
          str(int((picked & truth).sum())).rjust(5), str(int((~picked & truth).sum())).rjust(5),
          str(int((picked & ~truth).sum())).rjust(7), (str(round(acc, 1)) + " %").rjust(8))
print("기준선", "0".rjust(5), "0".rjust(5), str(int(truth.sum())).rjust(5), "0".rjust(7),
      (str(round(float((~truth).mean()) * 100, 1)) + " %").rjust(8))
false_2 = (sound["z_centroid"] > 2) & ~truth
print("임계값 2 헛맞춤 중  평균보다 높음", int((false_2 & (sound[COL] > center)).sum()), "줄 / 낮음",
      int((false_2 & (sound[COL] < center)).sum()), "줄")

# 해설: 정상 96줄의 평균·표준편차 두 숫자가 이 '모델' 입니다(교안 [4]). 이 숫자로 104줄을 한꺼번에 판정했습니다.
#       임계값 3 부터는 이상 8줄만 정확히 잡혀 숫자가 안 바뀝니다. 정상과 이상 사이가 비어 있어서입니다(교안 [17]·[18] 의 '빈 틈').
#       임계값을 2 로 내리면 정상인데 2 걸음 밖으로 나간 3줄이 헛맞춤이 되고, 정확도가 97.1% 로 내려갑니다. 더 잡은 이상은 없습니다.
#       헛맞춤 3줄 중 1줄은 높은 쪽, 2줄은 낮은 쪽입니다. 절댓값(|Z|)으로 판정하면 양쪽이 다 걸리니, 원인을 볼 때는 원래 열을 봅니다(교안 [16]·[18]).
#       자주 하는 실수: picked.sum() 을 '맞힌 줄' 로 읽는 것. sum 은 잡은 줄 전체이고, 그중 맞춤은 (picked & truth).sum() 입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    정상 96 줄 기준  평균 1784.0229 · 표준편차 108.6558
#    |Z| 범위: 0.01 ~ 10.76
#    임계값  잡음  맞춤  놓침  헛맞춤   정확도
#         2    11     8     0       3   97.1 %
#       2.5     9     8     0       1   99.0 %
#         3     8     8     0       0  100.0 %
#         4     8     8     0       0  100.0 %
#         5     8     8     0       0  100.0 %
#    기준선     0     0     8       0   92.3 %
#    임계값 2 헛맞춤 중  평균보다 높음 1 줄 / 낮음 2 줄


# =====================================================================
# [17-6] (6/8) 기준에 이상이 섞이면 - zero_crossing_rate 로 기준 세 가지 비교
# =====================================================================
#  쓰는 도구 : s.mean() · s.std() · s.quantile(0.25) · s.quantile(0.75) · (s >= 아래) & (s <= 위) · for 이름, 평균, 표준편차 in (...) · ((s - 평균) / 표준편차).abs() > 3 · format(값, "8.4f") · str(값).rjust(n)
#
#  현장에는 라벨이 없을 때가 많습니다. 라벨 없이 기준을 세우는 두 방법(전체 줄 그대로 / IQR 로 극단값을 먼저 거르기)을
#  라벨로 고른 기준과 나란히 놓고 성적을 비교합니다. 교안 [12]·[21] 이 rms 로 한 일을 zero_crossing_rate(소리의 거칠기)로 합니다.
#
#  주어진 것)  sound · LABEL · truth ([17-5]) · ZCR = "zero_crossing_rate" (아래 코드)
#  할 일)
#    1. 전체 104줄로 세운 평균·표준편차를 구하세요. (라벨 안 봄)
#    2. IQR 로 걸러내기: Q1 · Q3 · IQR = Q3 - Q1 · 경계 = Q1 - 1.5 x IQR ~ Q3 + 1.5 x IQR.
#       경계(소수 넷째), 경계 안에 남은 줄 수, 그중 실제 이상 수를 한 줄로 출력하세요.
#    3. 경계 안에 남은 줄로 평균·표준편차를 구하세요. (라벨 안 봄)
#    4. 세 기준(전체 104줄 / IQR 로 거른 줄 / 라벨로 고른 정상 96줄)으로 |Z| > 3 판정을 해서,
#       머리글 한 줄 뒤에 기준마다 "평균 · 표준편차 · 잡음 · 맞춤 · 놓침 · 헛맞춤 · 기준 이름" 을 한 줄씩 출력하세요. (for 로 세 기준을 한 번에. 한글 이름은 줄 끝에)
#    5. 전체 기준의 표준편차가 라벨 기준의 몇 배인지 소수 첫째 자리로 출력하세요.
#    -> 아래 화면처럼 6줄
#
#  ★ 전체 104줄로 세우면 이상을 몇 줄 놓칠까요? 교안의 rms(놓침 2)보다 많을까요, 적을까요?
#
#  ── 힌트 ── 교안 17 파일 [12] · [21] 참고. 이상이 섞이면 표준편차가 부풀어 '한 걸음' 이 길어집니다. IQR 경계는 08 교안 [6] 과 같은 식입니다.
#
ZCR = "zero_crossing_rate"  # 판정할 열

# TODO: 여기에 코드를 쓰세요

all_center, all_spread = float(sound[ZCR].mean()), float(sound[ZCR].std())
q1, q3 = sound[ZCR].quantile(0.25), sound[ZCR].quantile(0.75)
iqr = q3 - q1
inside = (sound[ZCR] >= q1 - 1.5 * iqr) & (sound[ZCR] <= q3 + 1.5 * iqr)
print("IQR 경계:", round(float(q1 - 1.5 * iqr), 4), "~", round(float(q3 + 1.5 * iqr), 4),
      " 남은 줄", int(inside.sum()), "· 그중 실제 이상", int((inside & truth).sum()))
iqr_center, iqr_spread = float(sound.loc[inside, ZCR].mean()), float(sound.loc[inside, ZCR].std())
lab_center, lab_spread = float(sound.loc[~truth, ZCR].mean()), float(sound.loc[~truth, ZCR].std())
print("    평균  표준편차  잡음  맞춤  놓침  헛맞춤  기준")
for name, c, s in (("전체 104줄", all_center, all_spread),
                   ("IQR 로 거른 줄", iqr_center, iqr_spread),
                   ("라벨로 고른 96줄", lab_center, lab_spread)):
    p = ((sound[ZCR] - c) / s).abs() > 3
    print(format(c, "8.4f"), format(s, "8.4f"),
          str(int(p.sum())).rjust(5), str(int((p & truth).sum())).rjust(5),
          str(int((~p & truth).sum())).rjust(5), str(int((p & ~truth).sum())).rjust(6), "", name)
print("전체 기준 표준편차는 라벨 기준의", round(all_spread / lab_spread, 1), "배")

# 해설: 전체 104줄에는 이상 8줄(0.19 근처 이상)이 섞여 있어서 표준편차가 약 4배로 부풀었습니다. 한 걸음이 길어지니 이상 3줄이 3 걸음 안에 숨었습니다(놓침 3).
#       교안의 rms(6.0배, 놓침 2)와 숫자는 다르지만 같은 일입니다. 오염된 기준은 열마다 다른 크기로 이상을 숨깁니다.
#       IQR 은 라벨을 안 보고도 이상 8줄을 전부 경계 밖으로 걸렀고, 남은 96줄이 라벨로 고른 96줄과 같아서 두 줄의 숫자가 똑같습니다(교안 [21] 과 같은 결과).
#       단 이 표가 쉬워서 그렇습니다. 이상이 많거나 정상과 겹치면 IQR 로도 다 못 거릅니다(교안 [21] '주의' 상자).
#       기준 이름을 줄 끝에 둔 이유: 한글은 화면에서 영문·숫자보다 두 배 넓게 찍혀서, 앞에 두면 숫자 칸이 어긋납니다.
#       자주 하는 실수: 표준편차는 멀리 떨어진 값이 섞이면 커지고, 빼면 작아진다는 것을 잊는 것. 그래서 기준을 어떻게 골랐는지 같이 적습니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    IQR 경계: 0.0544 ~ 0.111  남은 줄 96 · 그중 실제 이상 0
#        평균  표준편차  잡음  맞춤  놓침  헛맞춤  기준
#      0.0922   0.0392     5     5     3      0  전체 104줄
#      0.0813   0.0094     8     8     0      0  IQR 로 거른 줄
#      0.0813   0.0094     8     8     0      0  라벨로 고른 96줄
#    전체 기준 표준편차는 라벨 기준의 4.2 배


# =====================================================================
# [17-7] (7/8) 종합① 엔진 경보 - 기준 세 가지와 첫 경보 사이클, 저장하기
# =====================================================================
#  쓰는 도구 : engine[engine["cycle"] <= 20] · engine[engine[TARGET] == 0] · s.mean() · s.std() · ((s - 평균) / 표준편차).abs() > 3 · engine.loc[조건, "cycle"].tolist() · min(목록) if 목록 else "-" · pd.DataFrame({...}) · .round(2) · .astype(int) · .to_csv(경로, index=False, encoding="utf-8-sig") · os.path.exists(경로) · s.between(a, b) · .to_string(index=False) · format(값, "9.4f")
#
#  엔진 표 sensor_2 에 Z-score 경보를 겁니다. 기준을 세 가지로 세워 "경보가 고장 몇 사이클 전에 울리나" 를 비교하고,
#  라벨 없이 쓸 수 있는 '앞 20 사이클' 기준의 결과를 파일로 남깁니다. 교안 [12]·[15]·[20] 을 한 번에 하는 문제입니다.
#
#  주어진 것)  engine · TARGET · 저장 경로 OUT_PATH (아래 코드)
#  할 일)
#    1. 기준 줄 세 가지를 고르세요: 전체 40줄 / 라벨이 0 인 32줄 / 앞 20 사이클(cycle <= 20).
#    2. 기준마다 sensor_2 의 평균·표준편차를 구해 40줄 전부의 |Z| > 3 을 경보로 판정하고,
#       머리글 한 줄 뒤에 "평균 · 표준편차 · 경보 수 · 첫 경보 cycle · 맞춤 · 놓침 · 헛맞춤 · 기준 이름" 을 한 줄씩 출력하세요.
#       경보가 한 번도 없으면 첫 경보 cycle 은 "-" 로 찍으세요. (빈 목록에 min() 을 쓰면 ValueError)
#    3. 앞 20 사이클 기준으로 표를 만드세요: 열은 cycle · sensor_2 · z(소수 둘째) · alarm(0/1) · RUL · failure_soon
#    4. 그 표를 OUT_PATH 에 저장하고, 저장됐는지와 행 수를 출력하세요.
#    5. 표에서 cycle 26 ~ 33 줄만 출력하세요. (index=False)
#    -> 아래 화면처럼 14줄
#
#  ★ 40줄 전부로 기준을 세우면 경보가 몇 번 울릴까요? 라벨로 고른 32줄 기준과 앞 20 사이클 기준 중 첫 경보가 더 빠른 쪽은?
#
#  ── 힌트 ── 교안 17 파일 [12] · [15] · [20] 참고. 기준 줄은 셋이 다르지만 판정은 셋 다 40줄 전부에 합니다.
#            '값 if 조건 else 다른 값' 은 교안 [16] 의 ("이상" if abs(z_one) > 3 else "정상") 과 같은 모양입니다.
#
os.makedirs("../outputs/실습", exist_ok=True)  # 저장 폴더 (이미 있어도 OK)
OUT_PATH = "../outputs/실습/17_엔진_경보.csv"

# TODO: 여기에 코드를 쓰세요

broken = engine[TARGET] == 1
print("     평균  표준편차  경보  첫경보  맞춤  놓침  헛맞춤  기준")
for name, rows in (("전체 40줄", engine),
                   ("라벨 0 인 32줄", engine[engine[TARGET] == 0]),
                   ("앞 20 사이클", engine[engine["cycle"] <= 20])):
    c, s = float(rows["sensor_2"].mean()), float(rows["sensor_2"].std())
    alarm = ((engine["sensor_2"] - c) / s).abs() > 3
    cycles = engine.loc[alarm, "cycle"].tolist()
    first = min(cycles) if cycles else "-"
    print(format(c, "9.4f"), format(s, "7.4f"), str(len(cycles)).rjust(5), str(first).rjust(6),
          str(int((alarm & broken).sum())).rjust(5), str(int((~alarm & broken).sum())).rjust(5),
          str(int((alarm & ~broken).sum())).rjust(6), "", name)
early = engine[engine["cycle"] <= 20]
c, s = float(early["sensor_2"].mean()), float(early["sensor_2"].std())
z = ((engine["sensor_2"] - c) / s).abs()
result = pd.DataFrame({
    "cycle": engine["cycle"],
    "sensor_2": engine["sensor_2"],
    "z": z.round(2),
    "alarm": (z > 3).astype(int),
    "RUL": engine["RUL"],
    "failure_soon": engine[TARGET],
})
result.to_csv(OUT_PATH, index=False, encoding="utf-8-sig")
print("저장됨:", os.path.exists(OUT_PATH), " 행 수:", len(result))
print(result[result["cycle"].between(26, 33)].to_string(index=False))

# 해설: 40줄 전부로 세운 기준은 고장 임박 8줄(sensor_2 644.7~647.9)까지 섞여 표준편차가 1.71 로 부풀었습니다.
#         그래서 3 걸음이 너무 길어져 경보가 한 번도 안 울립니다(놓침 8). 교안 [12] 의 '오염된 기준' 이 가장 심하게 드러난 모습입니다.
#       라벨 0 인 32줄 기준은 cycle 26~32 처럼 이미 오르기 시작한 줄이 섞여 표준편차가 0.76 이고, 첫 경보가 cycle 32(RUL 8)입니다.
#       앞 20 사이클 기준은 표준편차 0.38 로 가장 좁아서 cycle 28(RUL 12)에 처음 울립니다. 헛맞춤은 4 로 가장 많지만,
#         그 4줄(cycle 28·29·31·32)은 고장 임박 바로 앞이라 '이른 경보' 로 읽을 수 있습니다(교안 [15]·[20]).
#       cycle 30 에서 |Z| 가 2.8 로 내려가 경보가 한 번 끊기는 것도 표에서 보입니다(교안 [20] '왜 그런가').
#       자주 하는 실수: 경보가 없는 기준에서 min(cycles) 를 그냥 쓰는 것. 빈 목록이라 ValueError 가 납니다. 그래서 if 로 '-' 를 씁니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#         평균  표준편차  경보  첫경보  맞춤  놓침  헛맞춤  기준
#     643.0382  1.7083     0      -     0     8      0  전체 40줄
#     642.2981  0.7585     9     32     8     0      1  라벨 0 인 32줄
#     642.0175  0.3801    12     28     8     0      4  앞 20 사이클
#    저장됨: True  행 수: 40
#     cycle  sensor_2    z  alarm  RUL  failure_soon
#        26    642.58 1.48      0   14             0
#        27    642.75 1.93      0   13             0
#        28    643.26 3.27      1   12             0
#        29    643.41 3.66      1   11             0
#        30    643.08 2.80      0   10             0
#        31    643.82 4.74      1    9             0
#        32    644.87 7.50      1    8             0
#        33    644.81 7.35      1    7             1


# =====================================================================
# [17-8] (8/8) 종합② 다른 데이터 - 진짜 모델은 기준선을 넘을까 (ai4i 설비 800줄)
# =====================================================================
#  쓰는 도구 : ai[열 목록] · DummyClassifier(strategy="most_frequent") · train_test_split(X, y, test_size=0.25, random_state=SEED, stratify=y) · DecisionTreeClassifier(max_depth=깊이, random_state=SEED) · accuracy_score · (y_test == 0).mean() · for depth in (1, 3, None) · str(depth).ljust(4)
#
#  소리·엔진 표는 정상과 이상이 떨어져 있어서 무엇을 해도 100점이 나왔습니다. 이번에는 정상과 고장이 겹쳐 있는 설비 표(ai, 800줄)에
#  [17-3]·[17-4] 를 그대로 겁니다. 기준선을 먼저 재고, 나무의 깊이(질문을 몇 번 이어 하나)를 1 · 3 · 끝까지(None) 로 바꿔 두 점수를 같이 봅니다.
#
#  주어진 것)  ai · NUMS (숫자 피처 다섯 개. 아래 코드) · 라벨 열 "고장여부" · SEED
#  할 일)
#    1. X = ai[NUMS], y = ai["고장여부"] 로 만드세요. 고장 비율(%)과 most_frequent 모델의 정확도(%)를 한 줄로 출력하세요.
#    2. test_size=0.25 · random_state=SEED · stratify=y 로 나누고, X학습·X테스트 크기와 y학습·y테스트 값별 줄 수를 출력하세요.
#    3. 깊이 1 · 3 · None 세 나무를 for 로 하나씩 학습용으로만 fit 하세요. (None = 더 나눌 수 없을 때까지 키우기)
#       깊이마다 "학습 점수(%) · 테스트 점수(%) · 테스트 고장 줄 중 맞힌 줄" 을 한 줄로 출력하세요.
#    4. 테스트 쪽 기준선('전부 정상' 정확도 %)을 출력하세요.
#    -> 아래 화면처럼 7줄
#
#  ★ 나무를 끝까지 키우면 학습 점수는 몇 % 가 될까요? 세 나무 중 테스트 점수가 기준선을 넘는 나무가 있을까요?
#
#  ── 힌트 ── 교안 17 파일 [5] · [7] 참고. 과적합의 신호는 '학습 점수는 높은데 테스트 점수는 낮다' 입니다.
#            제품타입(글자 열)과 UID(줄마다 다른 번호)는 피처에서 뺐습니다. 사이킷런에 글자를 그대로 주면 ValueError 가 납니다.
#
NUMS = ["공기온도_K", "공정온도_K", "회전속도_rpm", "토크_Nm", "공구마모_min"]  # 숫자 피처 다섯 개

# TODO: 여기에 코드를 쓰세요

X = ai[NUMS]
y = ai["고장여부"]
base = DummyClassifier(strategy="most_frequent").fit(X, y)
print("고장 비율:", round(float(y.mean()) * 100, 1), "%",
      " most_frequent 정확도:", round(accuracy_score(y, base.predict(X)) * 100, 1), "%")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=SEED, stratify=y)
print("X_train:", X_train.shape, " X_test:", X_test.shape)
print("y_train:", y_train.value_counts().to_dict(), " y_test:", y_test.value_counts().to_dict())
for depth in (1, 3, None):
    tree = DecisionTreeClassifier(max_depth=depth, random_state=SEED).fit(X_train, y_train)
    test_guess = tree.predict(X_test)
    print("깊이", str(depth).ljust(4),
          " 학습", round(accuracy_score(y_train, tree.predict(X_train)) * 100, 1), "%",
          " 테스트", round(accuracy_score(y_test, test_guess) * 100, 1), "%",
          " 고장 맞힘", int(((test_guess == 1) & (y_test == 1)).sum()), "/", int((y_test == 1).sum()))
print("테스트 기준선('전부 정상'):", round(float((y_test == 0).mean()) * 100, 1), "%")

# 해설: 이 표의 기준선은 94.0% 입니다. 깊이 1 나무는 테스트 94.0% · 고장 0줄로, 아무것도 안 배우는 모델과 성적이 같습니다.
#       끝까지 키운 나무(None)는 학습 100.0% 인데 테스트 87.0% 입니다. 학습 600줄을 통째로 외워서 처음 보는 200줄에서 무너진 것, 이것이 과적합입니다.
#       세 나무 모두 테스트 점수가 기준선 94.0% 를 못 넘었습니다. "모델을 만들었다 = 기준선보다 낫다" 가 아닙니다. 그래서 기준선을 꼭 같이 적습니다.
#       소리·엔진 표에서 쉽게 나온 100점은 교육용 데이터라서였습니다. 정상과 고장이 겹치는 현장 데이터에서는 이 모습이 흔합니다.
#       자주 하는 실수: 학습 점수만 보고 "100% 다!" 하는 것. 학습 점수는 외운 문제집 점수입니다.


# ---------------------------------------------------------------------
# ^^ 여기까지 치고 실행 -- 이렇게 나오면 맞습니다
# ---------------------------------------------------------------------
#    고장 비율: 6.0 %  most_frequent 정확도: 94.0 %
#    X_train: (600, 5)  X_test: (200, 5)
#    y_train: {0: 564, 1: 36}  y_test: {0: 188, 1: 12}
#    깊이 1     학습 94.0 %  테스트 94.0 %  고장 맞힘 0 / 12
#    깊이 3     학습 94.5 %  테스트 92.5 %  고장 맞힘 0 / 12
#    깊이 None  학습 100.0 %  테스트 87.0 %  고장 맞힘 3 / 12
#    테스트 기준선('전부 정상'): 94.0 %
