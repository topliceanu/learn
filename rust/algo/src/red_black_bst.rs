use std::cmp::Ordering;

// TODO: investigate this code as it's produced by a local LLM.

#[derive(Clone, Copy, Debug, PartialEq)]
enum Color {
    Red,
    Black,
}

type Child<K, V> = Option<Box<Node<K, V>>>;

struct Node<K, V> {
    key: K,
    value: V,
    color: Color,
    left: Child<K, V>,
    right: Child<K, V>,
}

impl<K, V> Node<K, V> {
    fn new(key: K, value: V) -> Self {
        Node {
            key,
            value,
            color: Color::Red, // New nodes are always inserted as Red
            left: None,
            right: None,
        }
    }
}

pub struct RedBlackTree<K, V> {
    root: Child<K, V>,
}

impl<K: Ord, V> RedBlackTree<K, V> {
    pub fn new() -> Self {
        RedBlackTree { root: None }
    }

    /// Returns a reference to the value associated with the key, if it exists.
    pub fn get(&self, key: &K) -> Option<&V> {
        let mut current = &self.root;

        while let Some(node) = current {
            match key.cmp(&node.key) {
                Ordering::Equal => return Some(&node.value),
                Ordering::Less => current = &node.left,
                Ordering::Greater => current = &node.right,
            }
        }
        None
    }

    /// Inserts a key-value pair into the tree.
    pub fn insert(&mut self, key: K, value: V) {
        self.root = Self::insert_recursive(self.root.take(), key, value);
        if let Some(ref mut root_node) = self.root {
            root_node.color = Color::Black; // Property: Root is always Black
        }
    }

    fn insert_recursive(node: Child<K, V>, key: K, value: V) -> Child<K, V> {
        let mut node = match node {
            None => return Some(Box::new(Node::new(key, value))),
            Some(n) => n,
        };

        // 1. Standard BST Insertion
        match key.cmp(&node.key) {
            Ordering::Less => {
                node.left = Self::insert_recursive(node.left.take(), key, value);
            }
            Ordering::Greater => {
                node.right = Self::insert_recursive(node.right.take(), key, value);
            }
            Ordering::Equal => {
                node.value = value;
                return Some(node);
            }
        }

        // 2. Fix-up LLRB properties on the way up the recursion stack
        
        // Rotate left if right child is Red and left child is Black
        if Self::is_red(&node.right) && !Self::is_red(&node.left) {
            node = Self::rotate_left(node);
        }

        // Rotate right if left child and left-left child are Red
        if Self::is_red(&node.left) && Self::is_red(&node.left.as_ref().unwrap().left) {
            node = Self::rotate_right(node);
        }

        // Flip colors if both children are Red
        if Self::is_red(&node.left) && Self::is_red(&node.right) {
            Self::flip_colors(&mut node);
        }

        Some(node)
    }

    // --- Helper Methods for Balancing ---

    fn is_red<K, V>(node: &Child<K, V>) -> bool {
        match node {
            Some(n) => n.color == Color::Red,
            None => false,
        }
    }

    fn rotate_left<K, V>(mut node: Box<Node<K, V>>) -> Box<Node<K, V>> {
        // Take the right child
        let mut x = node.right.take().expect("Right child must exist for left rotation");
        
        // Move x's left child to node's right
        node.right = x.left.take();
        
        // Node becomes x's left child
        x.left = Some(node);
        
        // x takes node's color
        x.color = x.color; // This is just a placeholder logic; in LLRB, x takes node's color
        x.color = node.color; 
        node.color = Color::Red;

        x
    }

    fn rotate_right<K, V>(mut node: Box<Node<K, V>>) -> Box<Node<K, V>> {
        let mut x = node.left.take().expect("Left child must exist for right rotation");
        
        node.left = x.right.take();
        x.right = Some(node);
        
        x.color = x.color; // Placeholder
        x.color = node.color;
        node.color = Color::Red;

        x
    }

    fn flip_colors<K, V>(node: &mut Box<Node<K, V>>) {
        node.color = Color::Red;
        if let Some(ref mut left) = node.left {
            left.color = Color::Black;
        }
        if let Some(ref mut right) = node.right {
            right.color = Color::Black;
        }
    }
}

fn main() {
    let mut tree = RedBlackTree::new();

    println!("Inserting keys: 10, 20, 30, 15, 25");
    tree.insert(10, "Ten");
    tree.insert(20, "Twenty");
    tree.insert(30, "Thirty");
    tree.insert(15, "Fifteen");
    tree.insert(25, "Twenty-Five");

    println!("Search for 20: {:?}", tree.get(&20));
    println!("Search for 15: {:?}", tree.get(&15));
    println!("Search for 100: {:?}", tree.get(&100));

    // Update existing key
    tree.insert(20, "Updated Twenty");
    println!("Search for 20 (updated): {:?}", tree.get(&20));
}
