class Solution(object):
    def reverseVowels(self, s):
        vowels ="aeiouAEIOU"
        vowel_list=[]
        arr=list(s)
        for char in arr:
            if char in vowels:
                vowel_list.append(char)
        vowel_list.reverse()
        j=0
        for i in range(len(arr)):
            if arr[i] in vowels:
                arr[i]=vowel_list[j]
                j+=1
        return"".join(arr)
