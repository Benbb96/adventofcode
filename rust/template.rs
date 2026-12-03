const YEAR: u16 = {{YEAR}};
const DAY: u8 = {{DAY}};

fn part1(input: &str) -> u64 {
    for line in input.lines() {
        println!("{line}");
    }
    0
}

fn part2(_input: &str) -> u64 {
    0
}

fn main() {
    let input = aoc::input(YEAR, DAY);
    println!("Partie 1 : {}", part1(&input));
    println!("Partie 2 : {}", part2(&input));
}

#[cfg(test)]
mod tests {
    use super::*;

    // Colle ici l'exemple de l'énoncé
    const EXAMPLE: &str = "\
";

    #[test]
    fn part1_example() {
        assert_eq!(part1(EXAMPLE), 0);
    }

    #[test]
    fn part2_example() {
        assert_eq!(part2(EXAMPLE), 0);
    }
}
