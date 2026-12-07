# calc

A tiny project used to try Loopn on a real repository.

## Statistics

### `mean(values)`

Returns the arithmetic mean of the numbers in `values`. Calling `mean(values)` with an empty list raises a `ValueError`.

### `median(values)`

Returns the median of the numbers in `values`, after sorting them. Calling `median(values)` with an empty list raises a `ValueError`. When `values` has an even number of elements, the median is the average of the two middle values.


### `mode(values)`

Returns the most common value in `values`. When several values tie for the highest count, the smallest such value is returned. Calling `mode(values)` with an empty list raises a `ValueError`.

### `stdev(values)`

Returns the population standard deviation of `values`. Calling `stdev(values)` with an empty list raises a `ValueError`.
