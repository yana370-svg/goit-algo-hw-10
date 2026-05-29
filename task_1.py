import time

COINS = (50, 25, 10, 5, 2, 1)

# Жадібний алгоритм
def find_coins_greedy(amount: int) -> dict:
    result = {}
    # Жадібний алгоритм вимагає порядку від більшого до меншого
    for coin in COINS:
        if amount == 0:
            break
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount -= count * coin
    return result

# Алгоритм динамічного програмування
def find_min_coins(amount: int) -> dict:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    coin_used = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in COINS:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin
                
    result = {}
    current = amount
    while current > 0:
        coin = coin_used[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
        
    return dict(sorted(result.items()))


if __name__ == "__main__":
    try:
        user_input = input("Введіть суму для видачі решти: ")
        amount = int(user_input)
        if amount < 0:
            print("Сума має бути невід'ємною.")
            exit(1)
    except ValueError:
        print("Помилка: введіть ціле число.")
        exit(1)

    # Вимірювання часу Жадібного алгоритму
    start_g = time.perf_counter()
    greedy_res = find_coins_greedy(amount)
    end_g = time.perf_counter()
    time_g_us = (end_g - start_g) * 1_000_000

    # Вимірювання часу Динамічного програмування
    start_dp = time.perf_counter()
    dp_res = find_min_coins(amount)
    end_dp = time.perf_counter()
    time_dp_us = (end_dp - start_dp) * 1_000_000

    # Вивід результатів
    print("\n" + "="*50)
    print(f"РЕЗУЛЬТАТИ ДЛЯ СУМИ: {amount}")
    print(f"Використані номінали: {COINS}")
    print("="*50)
    print(f"Жадібний алгоритм:")
    print(f"   Монети: {greedy_res}")
    print(f"   Час виконання: {time_g_us:.2f} мкс")
    print(f"\nДинамічне програмування:")
    print(f"   Монети: {dp_res}")
    print(f"   Час виконання: {time_dp_us:.2f} мкс")
    print("="*50)