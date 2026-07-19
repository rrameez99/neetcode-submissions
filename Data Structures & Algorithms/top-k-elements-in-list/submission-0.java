class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        HashMap<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < nums.length; i++){
            map.put(nums[i], map.getOrDefault(nums[i], 0) + 1);
        }    
        List<Integer> keys = new ArrayList<>(map.keySet());
        keys.sort((x,y) -> map.get(y) - map.get(x));

        int[] temp = new int[k];

        for(int j = 0; j < k; j++){
            temp[j] = keys.get(j);
        }
        return temp;
    }    
}
