class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> hashmap = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int num = nums[i];
            int diff = target - nums[i];

            if (hashmap.containsKey(diff)) {
                return new int[] {hashmap.get(diff), i};
            }
            hashmap.put(num, i); // number + index
        }
        return null;
    }
}
