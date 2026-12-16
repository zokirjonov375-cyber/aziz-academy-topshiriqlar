from datetime import date, timedelta
y1, m1, d1 = map(int, input().split())
y2, m2, d2 = map(int, input().split())
start = date(y1, m1, d1)
end = date(y2, m2, d2)
kun = start
count = 0
while kun <= end:
    if kun.weekday() >= 5:
        count += 1
    kun += timedelta(days=1)
print(count)
