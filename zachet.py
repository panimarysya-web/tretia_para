def shifr(sdvig, text, choice):
    result = ""
    for bukva in text:
        if 'a' <= bukva <= 'z':
            if choice == '1':
                result += chr((ord(bukva) - ord('a') + sdvig) % 26 + ord('a'))
            else:
                result += chr((ord(bukva) - ord('a') - sdvig) % 26 + ord('a'))
        elif 'A' <= bukva <= 'Z':
            if choice == '1':
                result += chr((ord(bukva) - ord('A') + sdvig) % 26 + ord('A'))
            else:
                result += chr((ord(bukva) - ord('A') - sdvig) % 26 + ord('A'))
        elif 'а' <= bukva <= 'я':
            if choice == '1':
                result += chr((ord(bukva) - ord('а') + sdvig) % 32 + ord('а'))
            else:
                result += chr((ord(bukva) - ord('а') - sdvig) % 32 + ord('а'))
        elif 'А' <= bukva <= 'Я':
            if choice == '1':
                result += chr((ord(bukva) - ord('А') + sdvig) % 32 + ord('А'))
            else:
                result += chr((ord(bukva) - ord('А') - sdvig) % 32 + ord('А'))
        else:
            result += bukva
    return result


if __name__ == "__main__":
    sdvig = int(input("Введите сдвиг: "))
    text = input("Введите фразу с которой будем работать: ")

    tutu = True
    while tutu:
        choice = input("Вы хотите зашифровать (1) или расшифровать (2) текст? ")
        if choice != '1' and choice != '2':
            print("Такого варианта не было, подумайте ещё")
        else:
            tutu = False

    result = shifr(sdvig, text, choice)
    print(result)

    if choice == '1':
        f = open(r"C:\Users\Мария\Desktop\opla.txt", 'w', encoding='utf-8')
        f.write("Закодированный текст:\n")
        f.write(result)
        f.close()
    else:
        f = open(r"C:\Users\Мария\Desktop\opla.txt", 'w', encoding='utf-8')
        f.write("Раскодированный текст:\n")
        f.write(result)
        f.close()