def make_it_equal(A, B):
    percent_index = A.find('%')

    if percent_index == -1:
        return "" if A == B else "-1"

    prefix = A[:percent_index]
    suffix = A[percent_index + 1:]

    if len(B) < len(prefix) + len(suffix):
        return "-1"

    if not B.startswith(prefix) or not B.endswith(suffix):
        return "-1"

    replacement = B[len(prefix): len(B) - len(suffix)]

    return replacement


if __name__ == "__main__":
    A = input().strip()
    B = input().strip()

    result = make_it_equal(A, B)
    print(result)
