package year2015.day12

internal fun partOne(input: String): Int =
  input.split(" ", ":", ",", "{", "}", "[", "]", "\n").mapNotNull { it.toIntOrNull() }.sum()
