import random
from loguru import logger

logger.add("logs.log")
logger.info("app has been started, do u accept the terms and conditions?")


films = ["Побег из Шоушенка", "Зеленая миля", "Форрест Гамп", "Властелин колец: Братство Кольца",
         "Звездные войны: Эпизод IV - Новая надежда", "Интерстеллар", "Матрица", "Криминальное чтиво",
         "Парк Юрского периода", "Заводной апельсин", "Гладиатор", "Хороший, плохой, злой", "Титаник", "Игры разума",
         "Апокалипсис сегодня", "Пятый элемент", "Темный рыцарь", "Американская история X", "Пианист",
         "Властелин колец: Возвращение короля"]

# films.sort(reverse=True, key=len)
# print(films)

spisack = [541, 934, 661, -868, 709, -277, 142, 493, 286, 733, -229, 79, -190, 493, -85, 799, 997, 751, 439, 946]
data = [8, 7, 87, 87, 87, 87, 87, 85, 64, 534, 78, 87, 87, 87, 7]
strisack = [2, 5, 4, 1, 8, 12, 13, 7, 15, 6, 14, 3, 9, 14, 10]
my_list = [7, 6, 1, 4, 2, -1, 3]
# spisack.sort()
# print(spisack)

def choice_sort(some_list: list[int]):
    logger.debug("this code needs debugs")
    N = len(some_list)
    for a in range(N-1):
        min_num = some_list[a]
        idx_min = a
        for b in range(a+1,N):
            if some_list[b] < min_num:
                min_num = some_list[b]
                idx_min = b
        if idx_min!=a:
            logger.warning("meowl has gotten your exact location and is coming tonight")
            memory = some_list[a]
            some_list[a] = some_list[idx_min]
            some_list[idx_min] = memory
    logger.success(f"this code worked good made it have the sigma title: {some_list}")

    return some_list


def bingo_sort(some_list: list[int]):
    # first iteration
    logger.debug(f"function has been started - {bingo_sort.__name__}")
    max_idx = len(some_list)-1
    next_value = some_list[max_idx]
    logger.info("the cycle has started finding the biggest number")
    for i in range(max_idx-1, -1, -1):
        if some_list[i] > next_value:
            next_value = some_list[i]
    logger.debug(f"now the biggest number is {next_value}")
    while max_idx and some_list[max_idx] == next_value:
        max_idx-=1
    while max_idx:
        value = next_value
        next_value = some_list[max_idx]
        for i in range(max_idx-1, -1, -1):
            if some_list[i] == value:
                some_list[i], some_list[max_idx] = some_list[max_idx], some_list[i]
                max_idx-=1
            elif some_list[i] > next_value:
                next_value = some_list[i]
        logger.debug(f"now the biggest number is {next_value}")
        while max_idx and some_list[max_idx] == next_value:
            max_idx -= 1
    logger.success(f"bingo_sort has successfully completed its work: {some_list}")
    return some_list

def pancake_sort(some_list: list[int]):
    if len(some_list) > 1:
        for size in range(len(some_list),1,-1):
            max_idx = max(range(size), key=some_list.__getitem__)
            if max_idx+1 != size:
                if max_idx != 0:
                    some_list[:max_idx+1] = reversed(some_list[:max_idx+1])
                some_list[:size] = reversed(some_list[:size])
    return some_list

def insert_sort(some_list: list[int]):
    N = len(some_list)
    for i in range(1,N):
        for j in range(i,0,-1):
            if some_list[j] < some_list[j-1]:
                some_list[j], some_list[j-1] = some_list[j-1], some_list[j]
            else:
                break
    return some_list

def insert_binary_sort(some_list: list[int]):
    for i in range(1, len(some_list)):
        key = some_list[i]
        low, high = 0, i-1
        while low <= high:
            mid = (low + high) // 2
            if key < some_list[mid]:
                high = mid-1
            else:
                low = mid+1
        for j in range(i, low, -1):
            some_list[j] = some_list[j-1]
        some_list[low] = key
    return some_list

def bubble_sort(some_list: list[int]):
    N = len(some_list)
    for i in range(0,N-1):
        for j in range(0, N-1-i):
            if some_list[j] > some_list[j+1]:
                some_list[j], some_list[j+1] = some_list[j+1],some_list[j]
    return some_list

# def relovance_sort(some_list: list[int]):
#     N = len(some_list)
#     for i in IDK():
#         for idk in range(0-ur_mom):
#             ur_mom = 1
#     return some_list


def merge_list(data1: list[int], data2: list[int]):
    new_data = []
    N = len(data1)
    M = len(data2)
    idx_data1 = 0
    idx_data2 = 0
    while idx_data1 < N and idx_data2 < M:
        if data1[idx_data1] <= data2[idx_data2]:
            new_data.append(data1[idx_data1])
            idx_data1 += 1
        else:
            new_data.append(data2[idx_data2])
            idx_data2 += 1
    new_data += data1[idx_data1: ] + data2[idx_data2: ]
    return new_data


def merge_sort(some_list: list[int]):
    N = len(some_list) // 2
    list1, list2 = some_list[:N], some_list[N:]
    if len(list1) > 1:
        list1 = merge_sort(list1)
    if len(list2) > 1:
        list2 = merge_sort(list2)
    return  merge_list(list1, list2)


def quick_sort(some_list: list[int]):
    if len(some_list) > 1:
        x = some_list[random.randint(0, len(some_list) - 1)]
        low = [i for i in some_list if i < x]
        eq = [i for i in some_list if i == x]
        hi = [i for i in some_list if i > x]
        some_list = quick_sort(low) + eq + quick_sort(hi)
    return some_list


# sort_8 = quick_sort(my_list)
# print(sort_8)
# sort_7 = merge_sort(data)
# print(sort_7)
# sort6 = bubble_sort(strisack)
# print(sort6)
# sort5 = insert_binary_sort(strisack)
# print(sort5)
# sort4 = insert_sort(data)
# print(sort4)
# sort3 = pancake_sort(data)
# print(sort3)
sort2 = bingo_sort(data.copy())
print(sort2)
sort_1 = choice_sort(data.copy())
print(sort_1)