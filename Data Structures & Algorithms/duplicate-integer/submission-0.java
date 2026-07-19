class Solution {
    public boolean hasDuplicate(int[] nums) {
        HashSet<Integer> comp = new HashSet<>();
        for (int i = 0; i < nums.length; i++){
            if (comp.contains(nums[i])){
                return true;
            }
            comp.add(nums[i]);
        }
        return false;
    }
}