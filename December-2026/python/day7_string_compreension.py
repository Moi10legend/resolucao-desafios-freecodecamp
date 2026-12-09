def compress_string(sentence: str):
    sentence = sentence.strip()
    if sentence == "":
            return "There are no words"
    words = sentence.split(" ")
    # words_and_repetition = [(words[0], 1)]
    # for i in range(1, len(words)):
    #     if words_and_repetition[i-1][0] != words[i]:
    #         words_and_repetition.append((words[i], 1))
    #     else:
    #         words_and_repetition
    
    message = ""
    actual_word = ""
    repetitions = 1
    for i in range(0, len(words)):
        if words[i] != actual_word:
            if message != "":
                if repetitions == 1:
                    message += " " + actual_word
                elif repetitions > 1:
                    message += f" {actual_word}({repetitions})"
                if i == len(words) - 1:
                    message += words[i]
            else:
                if repetitions == 1:
                    message += actual_word
                elif repetitions > 1:
                    message += f"{actual_word}({repetitions})"
                if i == len(words) - 1:
                    message += words[i]
            actual_word = words[i]
            repetitions = 1
        elif words[i] == actual_word:
            repetitions += 1
    return message

print(compress_string("yes yes yes please"))