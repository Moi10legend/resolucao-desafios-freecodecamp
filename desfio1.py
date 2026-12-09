def number_to_letter(string, num, biggest_letter, medium_letter, smallest_letter):
    if num == "1" or num == "2" or num == "3":
        string += smallest_letter * int(num)
    elif num == "4":
        string += smallest_letter + medium_letter
    elif num == "5":
        string += medium_letter
    elif num == "6":
        string += medium_letter + smallest_letter
    elif num == "7":
        string += medium_letter + smallest_letter * 2
    elif num == "8":
        string += medium_letter + smallest_letter * 3
    elif num == "9":
        string += smallest_letter + biggest_letter
    return string



def to_roman(num):

    string_num = str(num)
    array_nums = []
    array_roman_letters = ["I", "V", "X", "L", "C", "D", "M"] 
    string_roman_nums = ""
    counter = len(string_num)
    
    for number in string_num:
        if counter == 4:
            string_roman_nums += array_roman_letters[6] * int(number)
            counter -= 1
        elif counter == 3:
            string_roman_nums = number_to_letter(string_roman_nums, 
                             number, 
                             array_roman_letters[counter+3],
                             array_roman_letters[counter+2],
                             array_roman_letters[counter+1]) 
            counter -= 1
        elif counter == 2:
            string_roman_nums = number_to_letter(string_roman_nums, 
                             number, 
                             array_roman_letters[counter+2],
                             array_roman_letters[counter+1],
                             array_roman_letters[counter])
            counter -= 1
        elif counter == 1:
            string_roman_nums = number_to_letter(string_roman_nums, 
                             number, 
                             array_roman_letters[counter+1],
                             array_roman_letters[counter],
                             array_roman_letters[counter-1])
            
    return string_roman_nums
            
print(to_roman(2028))
print(to_roman(2029))
print(to_roman(2030))
print(to_roman(1937))


#Função otimizada

# def to_roman_optimized(num):
#     # Mapeamento direto de valores para símbolos
#     val = [
#         1000, 900, 500, 400,
#         100, 90, 50, 40,
#         10, 9, 5, 4,
#         1
#     ]
#     syb = [
#         "M", "CM", "D", "CD",
#         "C", "XC", "L", "XL",
#         "X", "IX", "V", "IV",
#         "I"
#     ]
#     roman_num = ""
#     i = 0
    
#     while num > 0:
#         # Quantas vezes o número atual cabe no valor romano?
#         # Ex: 2025 // 1000 = 2
#         for _ in range(num // val[i]):
#             roman_num += syb[i]
#             num -= val[i]
#         i += 1
        
#     return roman_num

# print(to_roman_optimized(2025))