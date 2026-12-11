
class Solution:
    def commonChars(self, words):
        common = list(words[0])
        
        for word in words[1:]:
            temp = []
            
            for ch in common:
                if ch in word:
                    temp.append(ch)
                    word = word.replace(ch, '', 1)
            
            common = temp
        
        return common
