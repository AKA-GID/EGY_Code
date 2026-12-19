from pathlib import Path
from csv import reader

# Три листа исходной таблицы сохранены как TSV (разделитель — табуляция).
def rows(name):
    with Path(__file__).with_name(name).open(encoding='utf-8-sig') as file:
        table = reader(file, delimiter='\t')
        next(table)  # пропускаем заголовки
        yield from table

shops = {i for i, area, address in rows('shops.tsv') if 'Прибрежная' in address}
grams = {i: int(weight) for i, dept, name, unit, weight, price in rows('products.tsv')
         if 'зефир' in name.lower()}

total = 0
for i, date, shop, item, amount, kind in rows('moves.tsv'):
    day, month, year = map(int, date.split('.'))
    if (year == 2025 and month == 6 and 5 <= day <= 19
            and shop in shops and item in grams and kind == 'Поступление'):
        total += int(amount) * grams[item]

print(total // 1000)  # в демоверсии масса в кг целая
