# # ===========================================chalesh1=================================
# def calculate_status(score):
#     if score >= 17:
#         return "عالی"
#     elif score >= 12:
#         return "قبول"
#     else:
#         return "مردود"
# students = {}
# for i in range(3):
#     name = input("نام دانشجو را وارد کنید: ")
#     score = float(input("نمره دانشجو را وارد کنید: "))
#     students[name] = score
# total = 0
# for score in students.values():
#     total += score
# average = total / 3
# print("میانگین نمرات:", average)
# with open("report_card.txt", "w", encoding="utf-8") as file:
#     for name, score in students.items():
#         status = calculate_status(score)
#         file.write("نام: " + name + "\n")
#         file.write("نمره: " + str(score) + "\n")
#         file.write("وضعیت: " + status + "\n")
#         file.write("-------------------\n")
# print("کارنامه با موفقیت ذخیره شد.")

#==================================chalesh2=====================================================
# def analyze_numbers(num_list):
#     even_count = 0
#     odd_count = 0
#     max_value = num_list[0]
#     for num in num_list:
#         if num % 2 == 0:
#             even_count += 1
#         else:
#             odd_count += 1
#         if num > max_value:
#             max_value = num
#     result = {
#         "even_count": even_count,
#         "odd_count": odd_count,
#         "max_value": max_value
#     }
#     return result
# numbers = []
# while True:
#     num = int(input("یک عدد وارد کنید (برای پایان 0): "))
#     if num == 0:
#         break
#     numbers.append(num)
# if len(numbers) > 0:
#     result = analyze_numbers(numbers)
#     print("تعداد اعداد زوج:", result["even_count"])
#     print("تعداد اعداد فرد:", result["odd_count"])
#     print("بزرگترین عدد:", result["max_value"])
# else:
#     print("هیچ عددی وارد نشده است.")
#     def analyze_numbers(num_list):
#         even_count = 0
#         odd_count = 0
#         max_value = num_list[0]
#         for num in num_list:
#             if num % 2 == 0:
#                 even_count += 1
#             else:
#                 odd_count += 1
#             if num > max_value:
#                 max_value = num
#         result = {
#             "even_count": even_count,
#             "odd_count": odd_count,
#             "max_value": max_value
#         }
#         return result
# numbers = []
# while True:
#     num = int(input("یک عدد وارد کنید (برای پایان 0): "))
#     if num == 0:
#         break
#     numbers.append(num)
# if len(numbers) > 0:
#     result = analyze_numbers(numbers)
#     print("تعداد اعداد زوج:", result["even_count"])
#     print("تعداد اعداد فرد:", result["odd_count"])
#     print("بزرگترین عدد:", result["max_value"])
# else:
#     print("هیچ عددی وارد نشده است.")

#=====================================chalesh3==========================================
# with open("raw_data.txt", "w") as file:
#     file.write("5\n")
#     file.write("-3\n")
#     file.write("8\n")
#     file.write("-2\n")
#     file.write("4\n")
# def process_file_data(input_file, output_file):
#     numbers = []
#     with open(input_file, "r") as file:
#         for line in file:
#             num = int(line)
#             if num > 0:
#                 numbers.append(num ** 2)
#     with open(output_file, "w") as file:
#         for num in numbers:
#             file.write(str(num) + "\n")
# process_file_data("raw_data.txt", "processed_data.txt")
# with open("processed_data.txt", "r") as file:
#     print("محتوای فایل خروجی:")
#     print(file.read())