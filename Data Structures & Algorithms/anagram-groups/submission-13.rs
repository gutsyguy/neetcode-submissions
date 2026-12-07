use std::collections::HashMap;


impl Solution {
    pub fn group_anagrams(strs: Vec<String>) -> Vec<Vec<String>> {
        let mut groups: HashMap<[u8; 26], Vec<String>> = HashMap::new();

        for s in &strs {
            let mut chars = [0u8; 26];

            for c in s.bytes(){
                chars[(c - b'a') as usize] += 1;
            }
            groups.entry(chars).or_default().push(s.clone());
        };

        groups.into_values().collect()
    }
}
