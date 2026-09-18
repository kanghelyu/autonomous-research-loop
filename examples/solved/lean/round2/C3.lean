import Mathlib

open Finset

/-- a_n = sum_{k=0}^{n} C(n,k)^2. Mathlib has the identity but not this
    definition, so the definition has to be written from scratch. -/
def arA (n : Nat) : Nat := (range (n + 1)).sum (fun k => (n.choose k) ^ 2)

/-- a_n = C(2n, n). -/
theorem ar_sum_sq_choose (n : Nat) : arA n = (2 * n).choose n := by
  simpa [arA] using Nat.sum_range_choose_sq n
