
seconds = int(input("Введите количество секунд (от 1 до 86400): "))

if 1 <= seconds <= 86400:
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    print(f"Текущее время: {hours:02d}:{minutes:02d}:{secs:02d}")
else:
    print("Ошибка: введите число от 1 до 86400")
