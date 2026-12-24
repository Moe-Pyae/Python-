# ans = "no"

# while ans.lower() != "yes":
#     ans = input("Do you want to continue? (yes/no): ")
#     if ans == "yes":
#         print("I love you too!")


# list = ['apple','banana','cherry']

# for fruit in list:
#     print(fruit)


# nums = [1,2,3,4,5]
# even_nums = []
# for num in nums:
#     if num % 2 == 0:
#         even_nums.append(num)
# print(even_nums)

# lists = ['Aung','Mg Mg','Hla Hla','Su Su']
# user_list = []

# for i in lists:
#     if lists.index(i) % 2 == 0:
#         user_list.append(i)
#         print(user_list)

# years =[1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010]
# leap_years = []
# for year in years:
#     if (year % 4 == 0 and year % 100 != 0 ) or (year % 400 == 0):
#         leap_years.append(year)
#         print(leap_years)

def area(width, length):
    result = width * length
    return result

test = area(3,4)

print(f"Output from Func : {test}")
    
