package JAVA;
class Solution {
    public void rotate(int[] nums, int k) {
        int n = nums.length;
        k=k%n;
        rev(nums,0,n-1);
        rev(nums,k,n-1);
        rev(nums,0,k-1);
    }
    public static void rev(int[] nums, int lp ,int hp){
        while (lp<hp){
            int t=nums[lp];
            nums[lp]=nums[hp];
            nums[hp] = t;
            lp+=1;
            hp-=1;
            }
    }
}