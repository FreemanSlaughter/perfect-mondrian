import Std

/-!
An exact, kernel-checked finite certificate for a strictly rectangular
perfect Mondrian partition. The canvas is 16128 by 13200 and each of its
24 rectangles has area 8870400. The geometric definition uses unit cells
with natural-number coordinates. No global lower bound on tile count is
claimed or assumed here.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

namespace StrictRectangular24

structure Rect where
  x : Nat
  y : Nat
  w : Nat
  h : Nat
  deriving DecidableEq, Repr

def tiles : List Rect := [
  ⟨0, 0, 768, 11550⟩,
  ⟨768, 0, 1280, 6930⟩,
  ⟨2048, 0, 14080, 630⟩,
  ⟨2048, 630, 1408, 6300⟩,
  ⟨3456, 630, 12672, 700⟩,
  ⟨3456, 1330, 1584, 5600⟩,
  ⟨5040, 1330, 11088, 800⟩,
  ⟨5040, 2130, 1848, 4800⟩,
  ⟨6888, 2130, 7700, 1152⟩,
  ⟨14588, 2130, 1540, 5760⟩,
  ⟨6888, 3282, 5775, 1536⟩,
  ⟨12663, 3282, 1925, 4608⟩,
  ⟨6888, 4818, 4200, 2112⟩,
  ⟨11088, 4818, 1575, 5632⟩,
  ⟨768, 6930, 1920, 4620⟩,
  ⟨2688, 6930, 6720, 1320⟩,
  ⟨9408, 6930, 1680, 5280⟩,
  ⟨12663, 7890, 3465, 2560⟩,
  ⟨2688, 8250, 2688, 3300⟩,
  ⟨5376, 8250, 1792, 4950⟩,
  ⟨7168, 8250, 2240, 3960⟩,
  ⟨11088, 10450, 5040, 1760⟩,
  ⟨0, 11550, 5376, 1650⟩,
  ⟨7168, 12210, 8960, 990⟩
]

def Contains (r : Rect) (x y : Nat) : Prop :=
  r.x ≤ x ∧ x < r.x + r.w ∧ r.y ≤ y ∧ y < r.y + r.h

instance (r : Rect) (x y : Nat) : Decidable (Contains r x y) :=
  inferInstanceAs (Decidable (_ ∧ _ ∧ _ ∧ _))

def Valid (r : Rect) : Prop :=
  0 < r.w ∧ 0 < r.h ∧ r.x + r.w ≤ 16128 ∧ r.y + r.h ≤ 13200 ∧
  r.w * r.h = 8870400 ∧ r.w ≠ r.h

instance (r : Rect) : Decidable (Valid r) :=
  inferInstanceAs (Decidable (_ ∧ _ ∧ _ ∧ _ ∧ _ ∧ _))

def Separated (r s : Rect) : Prop :=
  r.x + r.w ≤ s.x ∨ s.x + s.w ≤ r.x ∨
  r.y + r.h ≤ s.y ∨ s.y + s.h ≤ r.y

instance (r s : Rect) : Decidable (Separated r s) :=
  inferInstanceAs (Decidable (_ ∨ _ ∨ _ ∨ _))

def Noncongruent (r s : Rect) : Prop :=
  ¬ ((r.w = s.w ∧ r.h = s.h) ∨ (r.w = s.h ∧ r.h = s.w))

instance (r s : Rect) : Decidable (Noncongruent r s) :=
  inferInstanceAs (Decidable (¬ ((_ ∧ _) ∨ (_ ∧ _))))

theorem tile_count : tiles.length = 24 := by decide

theorem all_valid : ∀ r ∈ tiles, Valid r := by decide

theorem pairwise_separated : tiles.Pairwise Separated := by decide

theorem pairwise_noncongruent : tiles.Pairwise Noncongruent := by decide

theorem distinct_separated :
    ∀ r ∈ tiles, ∀ s ∈ tiles, r ≠ s → Separated r s := by decide

theorem covers (x y : Nat) (hx : x < 16128) (hy : y < 13200) :
    ∃ r ∈ tiles, Contains r x y := by
  by_cases hy0 : y < 630
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2048
    · refine ⟨⟨768, 0, 1280, 6930⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨2048, 0, 14080, 630⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy1 : y < 1330
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2048
    · refine ⟨⟨768, 0, 1280, 6930⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 3456
    · refine ⟨⟨2048, 630, 1408, 6300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨3456, 630, 12672, 700⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy2 : y < 2130
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2048
    · refine ⟨⟨768, 0, 1280, 6930⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 3456
    · refine ⟨⟨2048, 630, 1408, 6300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 5040
    · refine ⟨⟨3456, 1330, 1584, 5600⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨5040, 1330, 11088, 800⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy3 : y < 3282
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2048
    · refine ⟨⟨768, 0, 1280, 6930⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 3456
    · refine ⟨⟨2048, 630, 1408, 6300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 5040
    · refine ⟨⟨3456, 1330, 1584, 5600⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 6888
    · refine ⟨⟨5040, 2130, 1848, 4800⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx5 : x < 14588
    · refine ⟨⟨6888, 2130, 7700, 1152⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨14588, 2130, 1540, 5760⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy4 : y < 4818
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2048
    · refine ⟨⟨768, 0, 1280, 6930⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 3456
    · refine ⟨⟨2048, 630, 1408, 6300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 5040
    · refine ⟨⟨3456, 1330, 1584, 5600⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 6888
    · refine ⟨⟨5040, 2130, 1848, 4800⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx5 : x < 12663
    · refine ⟨⟨6888, 3282, 5775, 1536⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx6 : x < 14588
    · refine ⟨⟨12663, 3282, 1925, 4608⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨14588, 2130, 1540, 5760⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy5 : y < 6930
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2048
    · refine ⟨⟨768, 0, 1280, 6930⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 3456
    · refine ⟨⟨2048, 630, 1408, 6300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 5040
    · refine ⟨⟨3456, 1330, 1584, 5600⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 6888
    · refine ⟨⟨5040, 2130, 1848, 4800⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx5 : x < 11088
    · refine ⟨⟨6888, 4818, 4200, 2112⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx6 : x < 12663
    · refine ⟨⟨11088, 4818, 1575, 5632⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx7 : x < 14588
    · refine ⟨⟨12663, 3282, 1925, 4608⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨14588, 2130, 1540, 5760⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy6 : y < 7890
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2688
    · refine ⟨⟨768, 6930, 1920, 4620⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 9408
    · refine ⟨⟨2688, 6930, 6720, 1320⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 11088
    · refine ⟨⟨9408, 6930, 1680, 5280⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 12663
    · refine ⟨⟨11088, 4818, 1575, 5632⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx5 : x < 14588
    · refine ⟨⟨12663, 3282, 1925, 4608⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨14588, 2130, 1540, 5760⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy7 : y < 8250
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2688
    · refine ⟨⟨768, 6930, 1920, 4620⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 9408
    · refine ⟨⟨2688, 6930, 6720, 1320⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 11088
    · refine ⟨⟨9408, 6930, 1680, 5280⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 12663
    · refine ⟨⟨11088, 4818, 1575, 5632⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨12663, 7890, 3465, 2560⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy8 : y < 10450
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2688
    · refine ⟨⟨768, 6930, 1920, 4620⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 5376
    · refine ⟨⟨2688, 8250, 2688, 3300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 7168
    · refine ⟨⟨5376, 8250, 1792, 4950⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 9408
    · refine ⟨⟨7168, 8250, 2240, 3960⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx5 : x < 11088
    · refine ⟨⟨9408, 6930, 1680, 5280⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx6 : x < 12663
    · refine ⟨⟨11088, 4818, 1575, 5632⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨12663, 7890, 3465, 2560⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy9 : y < 11550
  · by_cases hx0 : x < 768
    · refine ⟨⟨0, 0, 768, 11550⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 2688
    · refine ⟨⟨768, 6930, 1920, 4620⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 5376
    · refine ⟨⟨2688, 8250, 2688, 3300⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 7168
    · refine ⟨⟨5376, 8250, 1792, 4950⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx4 : x < 9408
    · refine ⟨⟨7168, 8250, 2240, 3960⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx5 : x < 11088
    · refine ⟨⟨9408, 6930, 1680, 5280⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨11088, 10450, 5040, 1760⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hy10 : y < 12210
  · by_cases hx0 : x < 5376
    · refine ⟨⟨0, 11550, 5376, 1650⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx1 : x < 7168
    · refine ⟨⟨5376, 8250, 1792, 4950⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx2 : x < 9408
    · refine ⟨⟨7168, 8250, 2240, 3960⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    by_cases hx3 : x < 11088
    · refine ⟨⟨9408, 6930, 1680, 5280⟩, by decide, ?_⟩
      dsimp [Contains]
      omega
    refine ⟨⟨11088, 10450, 5040, 1760⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hx0 : x < 5376
  · refine ⟨⟨0, 11550, 5376, 1650⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  by_cases hx1 : x < 7168
  · refine ⟨⟨5376, 8250, 1792, 4950⟩, by decide, ?_⟩
    dsimp [Contains]
    omega
  refine ⟨⟨7168, 12210, 8960, 990⟩, by decide, ?_⟩
  dsimp [Contains]
  omega

theorem no_shared_cell (r s : Rect) (hsep : Separated r s) (x y : Nat) :
    ¬ (Contains r x y ∧ Contains s x y) := by
  simp only [Separated] at hsep
  simp only [Contains]
  omega

theorem unique_cell_cover (x y : Nat) (hx : x < 16128) (hy : y < 13200) :
    ∃ r ∈ tiles, Contains r x y ∧
      ∀ s ∈ tiles, Contains s x y → s = r := by
  obtain ⟨r, hr, hxy⟩ := covers x y hx hy
  refine ⟨r, hr, hxy, ?_⟩
  intro s hs hsxy
  by_cases heq : s = r
  · exact heq
  · have hsep := distinct_separated s hs r hr heq
    exact False.elim ((no_shared_cell s r hsep x y) ⟨hsxy, hxy⟩)

structure PerfectPartition : Prop where
  canvas_nonsquare : 16128 ≠ (13200 : Nat)
  count : tiles.length = 24
  valid : ∀ r ∈ tiles, Valid r
  disjoint : tiles.Pairwise Separated
  noncongruent : tiles.Pairwise Noncongruent
  coverage : ∀ x y : Nat, x < 16128 → y < 13200 → ∃ r ∈ tiles, Contains r x y
  uniqueness : ∀ x y : Nat, x < 16128 → y < 13200 →
    ∃ r ∈ tiles, Contains r x y ∧ ∀ s ∈ tiles, Contains s x y → s = r

theorem perfect_partition : PerfectPartition where
  canvas_nonsquare := by decide
  count := tile_count
  valid := all_valid
  disjoint := pairwise_separated
  noncongruent := pairwise_noncongruent
  coverage := covers
  uniqueness := unique_cell_cover

#print axioms perfect_partition
#print axioms covers
#print axioms unique_cell_cover
#print axioms no_shared_cell

end StrictRectangular24
