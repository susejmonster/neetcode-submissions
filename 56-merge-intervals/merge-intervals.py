class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        #[1,3][2,6][8,10][15,18]   [[1,6] []]
        #       i-1    i
        #    if num[l][1]>nums[r][0](end>start):
        #        merge()
        #    else do nothi   

        
        #merge(i,i+1): new = [nums[i][0] , nums[i+1][1]]
        #intervals[i] = nums[i+1] 
        #intervals[i] = new
        intervals.sort(key=lambda x:x[0])
        res=  [intervals[0]]
        
        for i in range(1,len(intervals)):
            if intervals[i][0]<=res[-1][1]:
                res[-1][1] = max(res[-1][1] , intervals[i][1])
            else:
                res.append([intervals[i][0] , intervals[i][1]])
        return res

