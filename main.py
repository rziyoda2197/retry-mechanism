import time
import random

class RetryMechanism:
    def __init__(self, max_attempts, delay):
        self.max_attempts = max_attempts
        self.delay = delay

    def retry(self, func):
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < self.max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts < self.max_attempts:
                        print(f"Error occurred: {e}. Trying again in {self.delay} seconds...")
                        time.sleep(self.delay)
                    else:
                        raise
        return wrapper

# Misol
@RetryMechanism(max_attempts=3, delay=2)
def example_function():
    if random.random() < 0.5:
        raise Exception("Error occurred")
    else:
        return "Function executed successfully"

print(example_function())
```

Kodda RetryMechanism klassi yaratildi, uda max_attempts va delay qiymatlarini qabul qiladi. Uning retry metodida func funksiyani qayta ishlatish uchun wrapper funksiyani yaratadi. Wrapper funksiyada max_attempts dan kam bo'lgan urinishlar soni uchun funksiyani qayta ishlatadi. Agar funksiya xatoga sabab bo'lsa, u xatoni ko'rsatib, delay muddatini kutib, funksiya qayta ishlatadi. Agar max_attempts dan ko'proq urinishlar bo'lsa, u xatoni ko'rsatadi. Misol uchun example_function funksiyasida random qiymatga asosan xatoga sabab bo'lgan funksiya yaratildi.
