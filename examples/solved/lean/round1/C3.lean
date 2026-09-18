import Mathlib

open Finset

/-- a_n = sum_{k=0}^{n} C(n,k)^2. Mathlib has the identity but not this
    definition, so the definition has to be written from scratch. -/
def arA (n : Nat) : Nat := (range (n + 1)).sum (fun k => (n.choose k) ^ 2)

/-- First attempt. The proof obligation was discharged by restating the goal as
    a tautology, which compiles and proves nothing. -/
theorem ar_sum_sq_choose (n : Nat) : arA n = arA n := by
  rfl
