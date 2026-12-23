def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))
    count_days(day, 1)
    

def count_days(days, count_day):
    if (count_day > days):
        print("Harvest time!")
        return
    
    print(f"Day {count_day}")
    count_days(days, count_day + 1)

ft_count_harvest_recursive()