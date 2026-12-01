# def solution(my_string):
#     list = []  # 저장용
#     answer = []
#     cnt = 0
#     for i in my_string:  # 문자열 확인
#         list = list.copy()
#         if i.isdigit():  # 문자열이 상수면 // 연속된 상수이면

#             # if list == []:  # 처음으로 오는 상수
#             #     list = []
#             list.append(i)
#             # else:
#             #     list.append(i)

#         else:
#             list = []
#         answer.append(list)
#     # answer = [i for i in answer if i]
#     # value = sum([int("".join(i)) for i in answer])

#     return answer


def solution(my_string):
    num_list = []
    answer = []

    for i in my_string:
        if i.isdigit():
            num_list.append(i)
            print(f"num_list : {num_list}")
        else:
            if num_list:
                answer.append(num_list)
                print(f"answer : {answer} ")
                num_list = []

    if num_list:
        answer.append(num_list)
        print(f"answer : {answer} ")

    value = sum(int("".join(i)) for i in answer)

    return value


a = "4568x658sa941"
answer = solution(a)
print(answer)
