nums = [3,8,12,6,20,9,2]
target = 12
flag = False


for i in range(len(nums)): 
# range ဘာမှမထည်.ရင် start တန်ဖိုး zero , 
# stop(exclusive) တန်ဖိုးက len(nums) လို့ ပေးထားလို. 
#length ရှိသလောက်

    if nums[i] == target:
        print(f"Target {target} found at index{1}")
        flag = True       
        break
    if not flag:
        print("Not found")



# for num in nums:
#     if target == num:
#         print("Item is foun")
#         break
#     else:
#         print("not found")


#************


# for i in range(len(nums)):
#     if nums[i] == target:
#         print(f"Target {target} found at index{1}")
#         break
#     else:
#         print("Not found")