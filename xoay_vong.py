
def rotate_v1(drivers, k):
    n = len(drivers)
    if n == 0:
        return []

    k %= n
    result = []

    for i in range(n):
        result.append(drivers[(i + k) % n])
    return result


def rotate_v2(drivers, k):
    n = len(drivers)
    if n == 0:
        return []

    k %= n
    return drivers[k:] + drivers[:k]


def next_round_message(drivers, k):
    if not drivers:
        return "Không có tài xế ưu tiên."
    if len(drivers) == 1:
        return "Tài xế ưu tiên tiếp theo: "
    result = rotate_v2(drivers, k)
    return f"Tài xế ưu tiên tiếp theo: {result[0]}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]

    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))

    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999),
          "| danh sách gốc:", fleet[0])
