# What is wrong with each file

- shop_a: nothing, this is the clean one
- shop_b: the last 28 days are 15% too low
- shop_c: the last 14 days are an exact copy of 14 days from January
- shop_d: each of the last 21 days has two rows; the first is a part-day count, 40% too low
- shop_e: day and month are swapped whenever the day is 12 or less, so the file seems to end in December
