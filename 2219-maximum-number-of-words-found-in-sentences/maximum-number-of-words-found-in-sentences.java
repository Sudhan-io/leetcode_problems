class Solution {
    public int mostWordsFound(String[] sentences) {
        int max=0;
        for(String S: sentences){
            if(S.split(" ").length>max) max=S.split(" ").length;
        }
        return max;
    }
}