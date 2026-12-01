
def balance_after(principal, rate, years):
    # Truong hop co so: sau 0 nam, so du bang tien gui ban dau
    if years == 0:
        return principal

    # Tinh so du cua nam truoc
    previous_balance = balance_after(principal, rate, years - 1)

    # Tinh lai tren so du dau nam va lam tron xuong
    interest = previous_balance * rate // 100

    # So du cuoi nam
    return previous_balance + interest


def history(principal, rate, years):
    # Truong hop co so: lich su nam 0
    if years == 0:
        return [principal]

    # Lay lich su cac nam truoc
    result = history(principal, rate, years - 1)

    # Lay so du cuoi nam truoc
    previous_balance = result[-1]

    # Tinh lai nam hien tai
    interest = previous_balance * rate // 100

    # Them so du cuoi nam hien tai vao lich su
    current_balance = previous_balance + interest
    result.append(current_balance)

    return result


# ==============================
# KICH BAN CHAY THU
# ==============================

print(
    "Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:",
    balance_after(10000000, 6, 1)
)

print(
    "Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:",
    balance_after(10000000, 6, 3)
)

print(
    "Lịch sử 3 năm:",
    history(10000000, 6, 3)
)

print(
    "Rút ngay trong năm đầu (0 năm):",
    balance_after(10000000, 6, 0)
)
