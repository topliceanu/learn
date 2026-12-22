use core::cmp::Ordering;
use std::collections::HashMap;

pub struct Roaring {
    storage: HashMap<u16, Block>
}

impl Roaring {
    // insert returns false if x is already present in the set.
    pub fn insert(&mut self, x: u32) {
        let (key, val) = Roaring::split(x) ;
        match self.storage.get(&key) {
            Some(block) => {
                match block {
                    Block::SortedArray(v) => {
                        if v.len() + 1 == MaxBlockSortedArraySize {
                            self.storage.delete(key);
                            self.storage.set(key, new_bitmap(v, val));
                            self.upgrade_sorted_array(key, val, block)
                        }
                    },
                    Block::Bitmap{storage, count} => {},
                    Block::RunContainer(v) => {},
                }
            },
            None => {
                let block = Block::SortedArray(vec![val]);
                self.storage.insert(key, block);
            },
        }
    }
    fn upgrade_sorted_array(key: u16, val: u16, block: Block::)
    fn split(x: u32) -> (u16, u16) {
        ((x >> 16) as u16, x as u16)
    }
    pub fn contains(&self, x: u32) -> bool {
        let (key, val) = Roaring::split(x) ;
        match self.storage.get(&key) {
            Some(block) => block.contains(val),
            None => false,
        }
    }

    pub fn rank(&self, x: u32) -> usize {
        
    }

    pub fn select(&self, rank: usize) -> u32 {

    }

    // intersection computes the intersection of self with other and stores it locally in sef.
    pub fn intersection(&mut self, other: &Roaring) {

    }

    // union computes the union of self and other and stores the result in-place in self.
    pub fn union(&mut self, other: &Roaring) {

    }
}

const MaxBlockSortedArraySize: usize = 4096;

pub enum Block {
    SortedArray(Vec<u16>),
    Bitmap{ storage: [u64; 1024], count: usize }, 
    RunContainer(Vec<(u16, u16)>) // Sorted array of (start, length)
}

impl Block {
    fn contains(&self, val: u16) -> bool {
        match &self {
            Block::SortedArray(v) => 
                if let Ok(_) = v.binary_search(&val) { true } else { false },
            Block::Bitmap{storage, count} => {
                if *count == 0 {
                    return false
                }
                let (slot, bit_mask) = ((val / 1024) as usize, 1 << (val % 1024));
                return storage[slot] & bit_mask == 1;
            },
            Block::RunContainer(v) => {
                if let Ok(_) = v.binary_search(|probe| {
                    if val < probe.0 {
                        Ordering::Less
                    } else if val > probe.0 + probe.1 {
                        Ordering::Greater
                    } else {
                        Ordering::Equal
                    }
                }) { true } else { false }
            },
        }
    }
}