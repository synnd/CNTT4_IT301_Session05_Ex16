
def rotate_v1(drivers, k):
    """Xoay trái danh sách tài xế bằng vòng lặp."""
    n = len(drivers)

    # Không có tài xế
    if n == 0:
        return []

    # Chuẩn hóa số bước xoay
    k %= n
    result = []

    # Lấy từng phần tử theo vị trí mới
    for i in range(n):
        result.append(drivers[(i + k) % n])

    return result


def rotate_v2(drivers, k):
    """Xoay trái danh sách tài xế bằng slicing."""
    n = len(drivers)

    # Không có tài xế
    if n == 0:
        return []

    # Chuẩn hóa số bước xoay
    k %= n

    # Cắt và ghép danh sách
    return drivers[k:] + drivers[:k]


def next_round_message(drivers, k):
    """Thông báo tài xế được ưu tiên sau k lượt."""
    n = len(drivers)

    # Không có tài xế
    if n == 0:
        return "Không có tài xế ưu tiên."

    # Chỉ có một tài xế
    if n == 1:
        return f"Chỉ có một tài xế ưu tiên: {drivers[0]}"

    # Xoay danh sách và lấy tài xế đầu tiên
    result = rotate_v2(drivers, k)

    return f"Sau {k} lượt, tài xế ưu tiên tiếp theo: {result[0]}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]

    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    print(next_round_message(["An"], 2))

    # Kiểm tra danh sách lớn
    fleet = [f"TX{k}" for k in range(100000)]

    print(
        next_round_message(fleet, 99999),
        "| danh sách gốc:", fleet[0]
    )
