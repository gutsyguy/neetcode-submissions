impl Solution {
    pub fn product_except_self(nums: Vec<i32>) -> Vec<i32> {
        let n = nums.len();
        let mut prefixes = vec![1; n];
        let mut suffixes = vec![1; n];
        let mut res = vec![0; n];

        let mut prefix = 1;
        let mut suffix = 1;

        for i in 0..n {
            prefixes[i] *= prefix;
            suffixes[n - 1 - i] *= suffix;

            prefix *= nums[i];
            suffix *= nums[n - 1 - i];
        };

        for j in 0..n {
            res[j] = suffixes[j] * prefixes[j];
        };
        
        return res;
    }
}
