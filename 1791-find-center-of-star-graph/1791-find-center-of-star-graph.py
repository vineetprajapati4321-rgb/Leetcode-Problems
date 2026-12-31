class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for i in edges[0]:
            b=True
            for j in range(len(edges)):
                if i not  in edges[j]:
                    b=False
            if b==True :
                
                return i