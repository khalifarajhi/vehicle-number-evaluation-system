# Vehicle Number Evaluation System
# College project by Khalifa Al Rajhi and Mukhtar Al Balushi (2022)
# Simple rule-based estimate for Oman plate numbers.

def category(number):
    digits = len(str(number))
    names = {1:'أحادي',2:'ثنائي',3:'ثلاثي',4:'رباعي',5:'خماسي'}
    return names.get(digits,'غير معروف')

def estimate(number):
    text = str(number)
    base = {1:25000,2:9000,3:2500,4:700,5:180}[len(text)]
    # smaller number = higher price
    price = base * (1 + (10 - int(text[0])) * 0.08)
    if len(set(text)) == 1 and len(text) > 1:
        price *= 1.8  # repeated number, e.g. 777
    elif text == text[::-1] and len(text) > 2:
        price *= 1.35 # similar / palindrome, e.g. 121
    if text.endswith('00'):
        price *= 1.25
    return round(price * 0.85), round(price * 1.15)

if __name__ == '__main__':
    n = int(input('Enter plate number: '))
    low, high = estimate(n)
    print('Category:', category(n))
    print(f'Estimated price: {low} - {high} OMR')
