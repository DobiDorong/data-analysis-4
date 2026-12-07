# =====================================================================
#  04 단원 정답 - Pandas 표 열기와 구조 보기 (8문제)
# =====================================================================
#  정답 파일입니다. 먼저 문제 파일을 직접 풀고 비교하세요.
#  저장소 폴더에서  python 실습\정답\04_Pandas_표열기와_구조보기_정답.py  로 돌립니다.
#  (맥은 python3 실습/정답/04_Pandas_표열기와_구조보기_정답.py)
#  문제마다 # 해설: 에 왜 이렇게 쓰는지, 자주 하는 실수를 적었습니다.
# =====================================================================

import os
import pandas as pd

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 세 줄은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 파일은 "12_metro_small.csv" 처럼 이름만으로 읽습니다.
# 저장이 필요한 문제(04-8)는 data 의 바로 위 폴더에 있는 outputs/실습/ 에 저장합니다.


# =====================================================================
# [04-1] (1/8) 열고 뼈대부터 보기
# =====================================================================
df = pd.read_csv("12_metro_small.csv", encoding="utf-8-sig")
print("shape:", df.shape)
print("열 이름:", list(df.columns))
print(df.dtypes.to_string())
print(df.head(2))
print(df.tail(2))
# 해설: 읽은 직후 shape 를 찍는 것이 습관입니다. 30 줄 표라서 (30, 7) 이 나와야 맞고, 다르면 읽는 방법부터 의심합니다.
# 측정시각과 가동상태는 글자라 str, 나머지 다섯은 소수라 float64 입니다.
# tail 은 0 부터 다시 세지 않고 원래 번호(28, 29)를 그대로 달고 옵니다. 행 이름표는 "그 줄의 이름" 입니다.
# 자주 하는 실수: df.shape() 처럼 괄호를 붙이면 TypeError. shape·columns·dtypes 는 괄호가 없습니다.


# =====================================================================
# [04-2] (2/8) 대괄호 한 겹과 두 겹 (함정 ②)
# =====================================================================
tool = pd.read_csv("10_mct_tool.csv", encoding="utf-8-sig")
a = tool["전류"]
b = tool[["전류"]]
print("한 겹:", type(a).__name__, a.shape)
print("두 겹:", type(b).__name__, b.shape)
print("두 열:", tool[["전류", "토크"]].shape)
print("한 겹 평균:", round(a.mean(), 2))
print("두 겹 평균:", b.mean().round(2).to_dict())
# 해설: "이름 하나를 주면 Series, 목록을 주면 DataFrame" 입니다. 안쪽 대괄호는 목록이라 이름이 하나여도 (40, 1) 표가 됩니다.
# 꺼낼 때는 오류가 나지 않아서, 나중에 .columns 를 부르다 AttributeError 가 나서야 알게 됩니다. 꺼낸 직후 shape 를 찍어 보세요.
# 자주 하는 실수: df["전류", "토크"] 처럼 목록 없이 쉼표로 쓰는 것. 목록은 [ ] 를 한 번 더 씁니다.


# =====================================================================
# [04-3] (3/8) 구분자가 다르면 오류 없이 한 열이 된다 (함정 ①)
# =====================================================================
bad = pd.read_csv("12_metro_compressor_semicolon.csv", encoding="utf-8-sig")
print("그냥 읽기:", bad.shape, "/ 열 개수:", len(bad.columns))
good = pd.read_csv("12_metro_compressor_semicolon.csv", encoding="utf-8-sig", sep=";")
print("sep 준 뒤:", good.shape)
comma = pd.read_csv("12_metro_compressor.csv", encoding="utf-8-sig")
print("쉼표 파일과 같나:", good.equals(comma))
print("저장압력 평균: %.2f" % good["저장압력"].mean())
# 해설: 오류가 한 줄도 안 납니다. 줄에 쉼표가 없으니 "줄 전체가 한 칸" 으로 읽혀 (200, 1) 이 되고, 문법상 틀린 곳이 없기 때문입니다.
# 이 사고를 잡는 길은 read_csv 바로 다음 줄에서 shape 를 찍는 것입니다. 열 수가 1 이면 구분자를 의심하세요.
# equals 가 True 면 "데이터는 멀쩡했고 읽는 방법만 틀렸다" 가 증명됩니다. 눈으로 비교하지 마세요.
# 자주 하는 실수: bad["저장압력"] 에서 KeyError 가 나자 열 이름 오타만 찾는 것. 원인은 몇 줄 위의 read_csv 입니다.


# =====================================================================
# [04-4] (4/8) 읽는 순간에 열·줄·날짜를 정하기 (함정 ⑧)
# =====================================================================
t = pd.read_csv(
    "12_metro_compressor.csv",
    encoding="utf-8-sig",
    usecols=["측정시각", "모터전류", "가동상태"],
    nrows=50,
    parse_dates=["측정시각"],
)
print("shape:", t.shape)
print("측정시각 dtype:", t.dtypes["측정시각"])
print("50줄의 기간:", t["측정시각"].max() - t["측정시각"].min())
raw = pd.read_csv("12_metro_small.csv", encoding="utf-8-sig", header=None)
print("header=None shape:", raw.shape)
# 해설: 손잡이는 쉼표로 이어 한 번에 줄 수 있습니다. 하나씩 따로 읽고 합치지 않습니다. usecols 는 열, nrows 는 줄을 줄입니다.
# parse_dates 를 안 주면 측정시각은 str(글자)이고 max()-min() 은 TypeError 입니다. 날짜로 읽어야 "1 days 17:10:15"(앞 50줄이 담은 1일 17시간 10분 15초) 같은 기간이 나옵니다.
# header=None 은 "열 이름 줄이 없는 파일" 취급이라, 원래 열 이름 줄(측정시각,압축압력,...)도 값 한 줄이 되어 30 줄이 31 줄이 됩니다. 오류는 없습니다.
# 자주 하는 실수: parse_dates="측정시각" 처럼 목록 없이 쓰는 것. 열 이름은 [ ] 목록으로 줍니다.


# =====================================================================
# [04-5] (5/8) info() 가 알려 주는 분모 (함정 ④)
# =====================================================================
df = pd.read_csv("12_metro_compressor.csv", encoding="utf-8-sig")
df.info()
print("오일온도 값 있는 칸:", int(df["오일온도"].count()), "/ 행 수", len(df))
print(df.isna().sum().to_string())
print("앞 3줄의 빈 칸:", int(df.head(3).isna().sum().sum()), "/ 표 전체:", int(df.isna().sum().sum()))
print(
    "오일온도 평균 %.1f도 (%d/%d 관측)"
    % (df["오일온도"].mean(), df["오일온도"].count(), len(df))
)
# 해설: 빈 칸은 shape·head·평균 어디에도 스스로 드러나지 않습니다. 열마다 값 있는 칸 수를 보여 주는 info() 로만 한눈에 보입니다.
# 빈 칸이 4번째 줄에 있어서 head() 에 걸릴 수는 있어도 head(3) 에는 안 보입니다. 앞 몇 줄로 "빈 칸 없음" 이라 말하면 안 됩니다.
# 평균 63.2 는 200개가 아니라 199개로 나눈 값입니다. 분모를 같이 적어야 읽는 사람이 오해하지 않습니다.
# 자주 하는 실수: print(df.info()) 로 감싸서 끝에 None 이 한 줄 더 찍히는 것.


# =====================================================================
# [04-6] (6/8) 처음 보는 표 ① - 유압 냉각기 시험 데이터 (함정 ⑤)
# =====================================================================
df = pd.read_csv("14_hydraulic.csv", encoding="utf-8-sig")
print("shape:", df.shape)
df.info()
print("표의 열 수:", df.shape[1], "/ describe 열 수:", df.describe().shape[1])
print(df.nunique().to_string())
print(df["밸브상태"].value_counts().to_string())
print(df["result"].value_counts(normalize=True).round(3).to_string())
# 해설: 8열 중 글자 열 넷(냉각기상태·운전부하·밸브상태·result)은 describe() 가 경고 없이 빼서 4열만 나옵니다. 열 수를 직접 비교해야 알아챕니다.
# 종류 수가 2~4 인 열은 "재는 열" 이 아니라 "세는 열" 입니다. 이런 열은 describe 가 아니라 value_counts 로 봅니다.
# 몇 열을 세는지 모를 때는 nunique 를 먼저 찍어 보면 볼 열·셀 열을 가를 수 있습니다.
# 자주 하는 실수: value_counts 의 합이 행 수보다 작은 것을 놓치는 것(빈 칸은 세지 않습니다). 여기서는 합이 120 입니다.


# =====================================================================
# [04-7] (7/8) 처음 보는 표 ② - 설비 고장 800건, 0/1 열 읽기 (함정 ⑦)
# =====================================================================
df = pd.read_csv("19_ai4i_샘플.csv", encoding="utf-8-sig")
print("shape:", df.shape, "/ 첫 열 이름:", list(df.columns)[0])
print("UID 종류 수:", df["UID"].nunique(), "/ 행 수", len(df))
print(df["제품타입"].value_counts().to_string())
print(df["고장여부"].describe().round(3).to_string())
print(
    "고장 비율: %.1f%% (%d/%d)"
    % (df["고장여부"].mean() * 100, df["고장여부"].value_counts()[1], len(df))
)
# 해설: UID 의 종류 수가 행 수(800)와 같으면 줄마다 다른 이름표, 즉 식별 열입니다. 식별 열은 평균을 낼 열이 아니라 줄을 구별하는 열입니다.
# 0/1 열의 describe 는 25%·50%·75% 가 전부 0 이고 std 도 뜻이 없습니다. 값이 두 가지뿐이라 네 토막으로 나눌 수 없기 때문입니다.
# 쓸 수 있는 줄은 mean 하나이고, 0/1 열의 mean 은 "1 의 비율" 입니다. 여기서는 고장 비율입니다.
# value_counts()[1] 은 값 이름으로 개수 하나를 꺼낸 것입니다(교안 [실습 ②] ④ 의 ["정지"] 와 같은 모양). 값이 숫자면 따옴표 없이 [1].
# 자주 하는 실수: 고장여부를 재는 열로 보고 중앙값·표준편차를 보고서에 쓰는 것. 세는 열은 value_counts 입니다.


# =====================================================================
# [04-8] (8/8) 종합 - 공구 표를 읽고, 평균을 의심하고, 요약표로 저장하기 (함정 ③ · ⑥ · ⑨)
# =====================================================================
tool = pd.read_csv("10_mct_tool.csv", encoding="utf-8-sig", dtype={"공구번호": "str"})
print(tool.dtypes.to_string())
print(tool["공구번호"].value_counts().to_dict())
print(
    "토크 mean %.2f / median %.1f / 배수 %.1f"
    % (tool["토크"].mean(), tool["토크"].median(), tool["토크"].mean() / tool["토크"].median())
)
sheet = pd.DataFrame(
    {
        "dtype": tool.dtypes.astype("str"),
        "값있는칸": tool.count(),
        "종류수": tool.nunique(),
    }
)
print(sheet.to_string())
out = os.path.join("..", "outputs", "실습")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "04_mct_구조요약.csv")
sheet.to_csv(path, encoding="utf-8-sig", index_label="열이름")
back = pd.read_csv(path, encoding="utf-8-sig")
print("다시 읽은 shape:", back.shape)
print("열 이름:", list(back.columns))
# 해설: 공구번호는 "덧셈을 할 일이 있나?" 로 판별합니다. 없으니 글자입니다. 그냥 읽으면 43000007 이 숫자로 읽혀 평균·std 에 섞이고, 앞이 0 인 번호는 0 이 사라집니다.
# 토크는 평균이 가운데 값의 5배 넘게 큽니다. 둘 중 틀린 숫자는 없고, 값이 튀거나(최대 147) 두 덩어리가 섞였다는 신호입니다. 보고할 때는 평균과 가운데 값을 같이 적으세요.
# 요약표는 한 줄이 열 하나이고 행 이름표(원래 열 이름)가 데이터입니다. index=False 로 버리면 어느 열의 요약인지 모르게 되므로 index_label 로 이름을 붙여 저장합니다.
# 자주 하는 실수: index_label 도 index=False 도 안 주면 이름표가 Unnamed: 0 열로 저장되어 다시 읽을 때 뜻 없는 열이 생깁니다.
