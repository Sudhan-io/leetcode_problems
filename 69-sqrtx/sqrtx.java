class Solution {
    public int mySqrt(int x) {
        long i=0;
        for(;i*i<=x;i++){
            if(i*i==x) return (int) i;
        }
        return (int) i-1;
    }
}