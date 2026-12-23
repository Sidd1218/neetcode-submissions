class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # max_area = 0
        # for i in range(0,len(heights)):
        #     for j in range(i+1,len(heights)):
        #         width = j - i
        #         container_height = min(heights[i],heights[j])		
        #         area  = width * container_height 		
        #         if area > max_area :
        #             max_area = area
        # return max_area

        max_area = 0
        left = 0
        right = len(heights) - 1
        
        while left < right :		
            width = right - left
            container_height = min(heights [left],heights[right])
            area  =width * container_height	
            
            if heights[left] < heights[right] : 
                left+=1
            else:
                right-=1

            if area > max_area :			
                max_area = area	
        return max_area