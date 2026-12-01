package year2026.day1

internal fun partTwo(input: List<String>): Long =
  input.groupingBy { it }
    .eachCount()
    .entries
    .sortedBy { it.value }
    .take(3)
    .fold(1L) { acc, (num, _) -> acc * num.toLong() }
