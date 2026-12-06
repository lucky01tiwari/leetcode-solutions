class Solution {
    public boolean isPowerOfThree(double n) {
        while(n>=3){
            n/=3;}
        if (n==1){
            return true;
        }
        return false;
    }
}