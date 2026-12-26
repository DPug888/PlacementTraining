string = input()
def num__vowel_consonant_present(str):
    nums = "1234567890"
    count_num = 0
    vowels = "AEIOUaeiou"
    count_vowels = 0
    consonants = "BCDFGHJKLMNPQRSTVWXYZbcdfghjklmnpqrstvwxyz"
    count_consonants = 0
    for i in str:
        if i in nums:
            count_num +=1
        if i in vowels:
            count_vowels +=1
        if i in consonants:
            count_consonants +=1
    return count_num, count_vowels, count_consonants
print(num__vowel_consonant_present(string))