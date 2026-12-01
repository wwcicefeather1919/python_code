ch = input("請輸入國文成績")
math = input("請輸入數學成績")
eng = input("請輸入英文成績")
print(f"{ch},{math},{eng}")
sum = ch + math + eng
print(f"{sum}")

sum = int(ch) + int(math) + int(eng)
print(f"{sum}")
avg = sum / 3
print(f"成績總數:{sum}，平均成績:{avg:.2f}")