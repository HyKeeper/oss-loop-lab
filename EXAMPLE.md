# Nested windows

Consider three windows, **(1, 10)**, **(2, 3)** and **(8, 12)**.

The second window contributes no new time. The third extends the original coverage by two units. The union should therefore be one window, **(1, 12)**. The current implementation returns two windows because it forgets that the first one extended to 10.
