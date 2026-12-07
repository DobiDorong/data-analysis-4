# =====================================================================
#  01 데이터분석이란 실습 7문제 -- csv 모듈과 기본 문법으로 직접 재 보기 -- 정답
# =====================================================================
#  푸는 법)
#   1. 정답 파일입니다. 저장소 폴더에서 돌려 문제 파일의 칸과 비교합니다.
#        맥      python3 실습/정답/01_데이터분석이란_정답.py
#        윈도우  python 실습\정답\01_데이터분석이란_정답.py
#   2. 「이렇게 나오면 맞습니다」 칸과 글자 하나까지 같으면 맞습니다.
#   3. 변수 이름은 직접 지으세요. ★ 는 돌리기 전에 답부터 적어 보라는 뜻입니다.
#   4. 쓰는 도구 줄에 함수 모양을 적어 뒀습니다. 외우지 말고 보고 쓰세요.
#      더 막히면 힌트에 적힌 교안 파일의 [섹션 번호]를 열어 같은 모양을 찾으세요.
#  이 파일은 파이썬 기본 도구(csv·for·딕셔너리·함수)만 씁니다. NumPy 는 02 단원부터입니다.
#  파일 읽기 3줄(with open ... rows = list(r))이 미리 적혀 있는 문제도 있습니다.
# =====================================================================

import os
import csv

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data"))
# 위 줄들은 이미 써 뒀습니다. 지우지 마세요.
# data 폴더를 작업 폴더로 잡아 줍니다. 그래서 파일은 "16_welding.csv" 처럼 이름만으로 읽습니다.

# =====================================================================
# [01-1] (1/7) 파일을 열어 구조부터 보기
# =====================================================================
with open("16_welding.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
print("열 이름:", header)
print("행 수:", len(rows), "/ 열 수:", len(header))
print("첫 줄:", rows[0])
print("마지막 줄:", rows[-1])
# 해설: next(r) 로 열 이름 줄을 먼저 꺼내야 rows 에 열 이름이 데이터로 섞이지 않습니다.
#       첫 줄 값에 따옴표가 붙어 나오는 건 숫자처럼 보여도 글자라는 뜻입니다. 계산 전에 float() 가 필요합니다.
#       자주 하는 실수: with 블록 밖에서 r 을 읽으면 파일이 이미 닫혀 오류가 납니다. 읽기는 블록 안에서 끝냅니다.
print()


# =====================================================================
# [01-2] (2/7) 한 열을 숫자로 바꿔 요약하기
# =====================================================================
with open("16_welding.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
currents = [float(row[1]) for row in rows]
avg = sum(currents) / len(currents)
print(f"개수 {len(currents)} / 평균 {avg:.1f} / 최대 {max(currents)} / 최소 {min(currents)}")
high = [c for c in currents if c > 8000]
print(f"8000 초과: {len(high)}건 ({len(high) / len(currents):.1%})")
# 해설: row[1] 은 글자라서 float() 로 감싸야 합니다. 그래서 최대·최소가 8592.0 처럼 소수로 나옵니다.
#       비율은 건수 / 전체 개수 입니다. 분모를 len(high) 로 잘못 쓰면 항상 100% 가 나옵니다.
#       자주 하는 실수: 번호를 한 칸 틀리면(0 부터 셉니다) 다른 열이 요약돼도 오류가 안 납니다. 첫 줄과 대조하세요.
print()


# =====================================================================
# [01-3] (3/7) 딕셔너리로 종류별 개수 세기
# =====================================================================
with open("18_열처리.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
counts = {}
for row in rows:
    counts[row[0]] = counts.get(row[0], 0) + 1
print("라인별 줄 수:", counts)
print("판정 종류:", sorted(set(row[6] for row in rows)))
total = 0
for line in counts:
    total += counts[line]
print("합계가 전체와 같은가:", total == len(rows))
# 해설: counts.get(키, 0) 은 처음 보는 키일 때 0 에서 시작하게 해 줍니다. counts[키] 로 바로 읽으면 KeyError 입니다.
#       set 은 순서가 매번 다를 수 있어서 보여 줄 때는 sorted 로 줄 세웁니다.
#       for line in counts: 는 딕셔너리의 키를 하나씩 꺼냅니다(문제의 쓰는 도구 for 키 in counts: 와 같은 모양). total += counts[line] 은 [10] 의 blank += 1 과 같은 더하기입니다.
#       주의: 이렇게 .get 으로 '나오는 키를 모두' 세면 합계는 늘 len(rows) 라서 이 검산은 항상 True 입니다.
#       칸 번호를 잘못 써도(예: 번호 1) True 가 나오니 이 검산으로는 못 잡습니다. 그 실수는 출력된 키가 주간·야간·특근인지 눈으로 봐서 잡습니다.
#       합계 검산이 힘을 쓰는 건 교안 [6-1] 처럼 이름을 손으로 적어 골라 셀 때입니다. 이름 하나를 오타 내면 합이 전체보다 작아져 False 가 됩니다.
print()


# =====================================================================
# [01-4] (4/7) 함수로 묶어 라인끼리 비교하기
# =====================================================================
with open("18_열처리.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
def stat(values):
    return {
        "개수": len(values),
        "평균": round(sum(values) / len(values), 2),
        "최대": max(values),
        "최소": min(values),
    }


for line in ("주간", "야간", "특근"):
    temps = []
    for row in rows:
        if row[0] == line:
            temps.append(float(row[1]))
    print(line, stat(temps))
print("전체", stat([float(row[1]) for row in rows]))
# 해설: 함수는 정의만으론 실행되지 않고 stat(...) 으로 불러야 합니다. 값 여러 개를 딕셔너리로 돌려주면 s["평균"] 처럼 이름으로 꺼낼 수 있습니다.
#       라인 이름을 오타 내면("주 간") 줄이 0개가 되어, 개수를 찍기도 전에 stat 안의 sum/len 에서 ZeroDivisionError 로 멈춥니다.
#       이 에러가 나면 이름 오타부터 의심하세요. 개수를 같이 찍는 건 줄 수가 예상(100·99·98)과 맞는지 눈으로 대조하려는 것입니다.
#       자주 하는 실수: float() 를 빼면 글자의 sum 이 되어 TypeError 가 납니다.
print()


# =====================================================================
# [01-5] (5/7) 평균에서 멀리 떨어진 줄 찾기
# =====================================================================
with open("11_diecasting_series.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
# 메모: 사이클타임 값을 담습니다(이름만 01-2 에서 쓰던 currents 를 다시 쓴 것, 전류 아님).
currents = [float(row[1]) for row in rows]
avg = sum(currents) / len(currents)
gaps = [abs(t - avg) for t in currents]
spread = sum(gaps) / len(gaps)
print(f"평균 {avg:.2f} / 흔들림 {spread:.2f}")
for k in (2, 3):
    far = [row for row in rows if abs(float(row[1]) - avg) > k * spread]
    print(f"흔들림 {k}배 초과: {len(far)}건")
    for row in far[:3]:
        print(f"  시점 {row[0]:>2}  사이클타임 {row[1]:>7}")
# 해설: 부호를 없애려고 abs 를 씁니다. 안 쓰면 위·아래 거리가 서로 상쇄되어 spread 가 0 에 가까워집니다.
#       k 는 데이터가 정해 주지 않는 사람의 약속입니다. 그래서 두 값을 다 돌려 보고 건수가 얼마나 바뀌는지 봅니다.
#       자주 하는 실수: row[1] 은 글자라서 float() 없이 평균과 빼면 TypeError 가 납니다. 또 극단값 하나가 평균과 흔들림을 같이 끌어올려 다른 이상값을 숨길 수 있습니다(03 단원 [10]).
print()


# =====================================================================
# [01-6] (6/7) 빈 칸이 섞이면 -- 터뜨려 보고 막기
# =====================================================================
with open("16_diecasting.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
for i in range(len(header)):
    blank = 0
    for row in rows:
        if row[i] == "":
            blank += 1
    if blank > 0:
        print(f"빈 칸 {blank:>2}개 - {header[i]}")
try:
    pressures = [float(row[2]) for row in rows]
    print("평균", sum(pressures) / len(pressures))
except ValueError as e:
    print(type(e).__name__, "-", e)
good = [float(row[2]) for row in rows if row[2] != ""]
print(f"사용 가능 {len(good)}개 / 평균 {sum(good) / len(good):.2f}")
# 해설: 빈 칸은 "" (아무 글자도 없는 글자) 라서 float("") 이 ValueError 를 냅니다. 방어는 변환 전에 if row[2] != "" 로 거릅니다.
#       평균은 사용 가능한 개수로 나눕니다. 전체 줄 수로 나누면 빈 칸을 0 으로 친 것과 같아 평균이 작아집니다.
#       자주 하는 실수: try 안에서 except 를 "오류 이름 없이" 쓰면 다른 오류까지 삼킵니다. 이 문제는 ValueError 로 한정했습니다.
print()


# =====================================================================
# [01-7] (7/7) 종합 -- 제품 타입별 고장률을 큰 순으로
# =====================================================================
with open("19_ai4i_샘플.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f)
    header = next(r)
    rows = list(r)
count = {}
fail = {}
for row in rows:
    t = row[1]
    count[t] = count.get(t, 0) + 1
    if row[7] == "1":
        fail[t] = fail.get(t, 0) + 1
pairs = [(t, fail.get(t, 0) / count[t]) for t in count]
all_rate = sum(fail.values()) / len(rows)
for t, rate in sorted(pairs, key=lambda p: -p[1]):
    mark = "높음" if rate > all_rate else "낮음"
    print(f"{t:<3}{count[t]:>5}줄  {rate:.1%}  {mark}")
print(f"전체 고장률 {all_rate:.1%}")
print("줄 수 검산:", sum(count.values()) == len(rows))
# 해설: fail.get(t, 0) 으로 고장이 한 번도 없는 타입도 0 으로 읽습니다. fail[t] 로 읽으면 KeyError 가 날 수 있습니다.
#       sorted(..., key=lambda p: -p[1]) 에서 p 는 (타입, 고장률) 한 쌍이고 p[1] 이 고장률입니다. 마이너스를 붙여 큰 것부터 세웁니다.
#       자주 하는 실수: 줄 수가 적은 타입의 비율은 흔들립니다. 고장률만 보지 말고 줄 수를 같이 보세요. 이 값이 현장에서 무엇을 뜻하는지는 설명 문서가 없어 확인 못 했습니다.
print()
