package year2026.day1

internal fun partOne(input: List<String>): Long =
  input.groupingBy { it }
    .eachCount()
    .entries
    .sortedBy { it.value }
    .takeLast(3)
    .fold(1L) { acc, (number, _) -> acc * number.toLong() }
