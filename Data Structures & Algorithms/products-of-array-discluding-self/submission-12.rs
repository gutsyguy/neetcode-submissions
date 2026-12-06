impl Solution {
    pub fn product_except_self(nums: Vec<i32>) -> Vec<i32> {
        let n = nums.len();
        let mut res = vec![1; n];

        let mut prefix = 1;
        let mut suffix = 1;

        for i in 0..n {
            res[i] *= prefix;
            res[n - 1 - i] *= suffix;

            prefix *= nums[i];
            suffix *= nums[n - 1 - i];
        };

        return res;
    }
}
