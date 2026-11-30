package JAVA;
class Solution {
    public boolean isPalindrome(int x) {
        int num = x ;
        if (x<0){
            return false;
        }
        int rev=0;
        while (x>0){
            int d=x%10;
            rev=rev*10+d;
            x=x/10;

        }
    
    return rev==num;
    }
}