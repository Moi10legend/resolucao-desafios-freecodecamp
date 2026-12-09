def is_valid_isbn_13(text: str):
    nums_list = []
    new_text = text.replace("-","")
    mult_result = 0
    try:
        for num in new_text:
            nums_list.append(int(num))

        if len(nums_list) != 13:
            return False
        
        for i,num in enumerate(nums_list):
            if i % 2 != 0:
                mult_result += num * 3
            else:
                mult_result += num

        if mult_result % 10 != 0:
            return False
        return True
    except Exception:
        return False

print(is_valid_isbn_13("9-7-8-0-1-3-4-7-5-7-5-9-9"))
        
