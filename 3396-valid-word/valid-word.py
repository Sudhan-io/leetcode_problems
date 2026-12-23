class Solution:
    def isValid(self, word: str) -> bool:
        if(len(word)<3):
            return False

        v=0
        c=0

        for x in word:
            if('a'<=x<='z' or 'A'<=x<='Z'):
                if(x in ['a','e','i','o','u','A','E','I','O','U']):
                    v+=1
                else:
                    c+=1
            elif('0'<=x<='9'):
                v=v
            else:
                return False
            
        if(v>=1 and c>=1):
            return True
        else:
            return False

