import random

""" 
==================================================
自力で書いた解答: 仕様通りに動きはするが、コードが冗長】
==================================================
def main():
    select = random.randint(1, 100)
    count = 1

    print("1 から 100 までの数字を当ててください。")
    user_guess = int(input("入力してください: "))

    while user_guess != select:
        if user_guess > select:
            print("もっと小さい数字です")
        elif user_guess < select:
            print("もっと大きい数字です")

        count += 1
        user_guess = int(input("入力してください: "))

    print("正解！", count, " 回で当てました")
"""

"""
=========================================
AIと一緒に書いたコード（ストレッチ課題も含む）
=========================================
"""
def main():
    count = 0

    print("1. 易しい:1~10 / 2. 普通:1~100 / 3. 難しい:1~1000")
    print("注意: 10回以内に当てられなければゲームオーバー")

    while True:
        try:
            chose_level = int(input("難易度を選択し、番号を入力してください: "))
        except ValueError:
            print("1~3 の番号を入力してください")
            continue

        if not 1 <= chose_level <= 3:
            print("1~3 の番号を入力してください")
            continue

        break

    levels = {1: 10, 2: 100, 3: 1000}
    max_num = levels[chose_level]

    select = random.randint(1, max_num)

    while True:
        try:
            user_guess = int(input("入力してください: "))
        except ValueError:
            print(f"1~{max_num} の数字を入力してください")
            continue

        if not 1 <= user_guess <= max_num:
            print(f"1~{max_num} の数字を入力してください")
            continue

        count += 1

        if user_guess == select:
            print("正解です！", count,  " 回で当てました")
            result = f"難易度: {chose_level} / 結果: {count}回目で正解 / 正解: {select}"
            break
        elif count >= 10:
            print("GAME OVER")
            result = f"難易度: {chose_level} / 結果: GAME OVER / 正解: {select}"
            break
        else:
            diff = abs(user_guess - select)
            
            if user_guess > select:
                direction = "小さい"
            else:
                direction = "大きい"

            if diff >= max_num * 0.5:
                print(f"もっと{direction}数字です")
            elif diff >= max_num * 0.2:
                print(f"もう少し{direction}数字です")
            else:
                print(f"惜しい！あと少し{direction}数字です")

    filename = "history.txt"
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{result}\n")

if __name__ == "__main__":
    main()