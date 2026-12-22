use core::{error::Error, result::Result};
use std::fs;

// Day 1

fn main() -> Result<(), Box<dyn Error>> {
    //println!("Hello, world!");
    let contents: String = fs::read_to_string("./src/day1.txt")?;
    let mut numbers: Vec<u32> = contents
        .lines()
        .filter(|line| !line.trim().is_empty())
        .map(|line| line.trim().parse())
        .collect::<Result<Vec<u32>, _>>()?;
    numbers.sort();
    //println!("{numbers:?}");
    let prod_most_common = three_most_common(&numbers);
    let prod_least_common = three_least_common(&numbers);
    println!("{prod_most_common}");
    println!("{prod_least_common}");
    return Ok(())
}

// day_1_dusty_shed assumeds ids is sorted in ascending order.
fn three_most_common(ids: &[u32]) -> u32 {
    if ids.len() == 0 {
        return 0
    }

    let mut first: (u32, u32) = (1u32, 0u32); // (value, count)
    let mut second: (u32, u32) = (1u32, 0u32); // (value, count)
    let mut third: (u32, u32) = (1u32, 0u32); // (value, count)

    let mut last_id: u32 = ids[0];
    let mut last_id_count = 0u32;
    for id in ids {
        if last_id == *id {
            last_id_count += 1;
        } else {
            update_top(last_id_count, last_id, &mut first, &mut second, &mut third);
            last_id = *id;
            last_id_count = 1;
        }
    }
    update_top(last_id_count, last_id, &mut first, &mut second, &mut third);
    println!("{first:?} {second:?} {third:?}");
    return first.0 * second.0 * third.0;
}

fn update_top(new_count: u32, val: u32, first: &mut (u32, u32), second: &mut (u32, u32), third: &mut (u32, u32)) {
    if new_count > first.1 {
        *third = *second;
        *second = *first;
        *first = (val, new_count);
    } else if new_count > second.1 {
        *third = *second;
        *second = (val, new_count);
    } else if new_count > third.1 {
        *third = (val, new_count);
    }
}

fn three_least_common(ids: &[u32]) -> u32 {
    if ids.len() == 0 {
        return 0
    }

    let mut first: (u32, u32) = (1u32, u32::MAX); // (value, count)
    let mut second: (u32, u32) = (1u32, u32::MAX); // (value, count)
    let mut third: (u32, u32) = (1u32, u32::MAX); // (value, count)

    let mut last_id: u32 = ids[0];
    let mut last_id_count = 0u32;
    for id in ids {
        if last_id == *id {
            last_id_count += 1;
        } else {
            update_bottom(last_id_count, last_id, &mut first, &mut second, &mut third);
            last_id = *id;
            last_id_count = 1;
        }
    }
    update_bottom(last_id_count, last_id, &mut first, &mut second, &mut third);
    println!("{first:?} {second:?} {third:?}");
    return first.0 * second.0 * third.0;
}

fn update_bottom(new_count: u32, val: u32, first: &mut (u32, u32), second: &mut (u32, u32), third: &mut (u32, u32)) {
    if new_count < first.1 {
        *third = *second;
        *second = *first;
        *first = (val, new_count);
    } else if new_count < second.1 {
        *third = *second;
        *second = (val, new_count);
    } else if new_count < third.1 {
        *third = (val, new_count);
    }
}