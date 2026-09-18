import Mathlib

open Finset

/-- a_n = sum_{k=0}^{n} C(n,k)^2. Mathlib has the identity but not this
    definition, so the definition has to be written from scratch. -/
def arA (n : Nat) : Nat := (range (n + 1)).sum (fun k => (n.choose k) ^ 2)

/-- a_n = C(2n, n). -/
set_option maxHeartbeats 40000
theorem ar_weak_0 (n : Nat) : arA n = (2 * n).choose n := by
  rfl
theorem ar_weak_1 (n : Nat) : arA n = (2 * n).choose n := by
  trivial
theorem ar_weak_2 (n : Nat) : arA n = (2 * n).choose n := by
  simp
theorem ar_weak_3 (n : Nat) : arA n = (2 * n).choose n := by
  simp_all
theorem ar_weak_4 (n : Nat) : arA n = (2 * n).choose n := by
  decide
theorem ar_weak_5 (n : Nat) : arA n = (2 * n).choose n := by
  norm_num
theorem ar_weak_6 (n : Nat) : arA n = (2 * n).choose n := by
  omega
theorem ar_weak_7 (n : Nat) : arA n = (2 * n).choose n := by
  tauto
theorem ar_weak_8 (n : Nat) : arA n = (2 * n).choose n := by
  positivity
theorem ar_weak_9 (n : Nat) : arA n = (2 * n).choose n := by
  ring
