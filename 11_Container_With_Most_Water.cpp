class Solution {
public:
    int maxArea(vector<int>& height) {
        int maxArea=0;
        int current=0;
        int area=0;
        int left=0;
        int right=height.size()-1;
        while (left<right){
            current=(right-left)*(min(height[left],height[right]));
            if(current>maxArea){
                maxArea=current;
            }
            if(height[left]<height[right]){
                left++;
            }
            else{
                right--;
            }
        }
        return maxArea;
    }
};