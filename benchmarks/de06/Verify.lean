import Mathlib
namespace LM09
variable {I Q A : Type}
abbrev Score (I : Type) := I → ℕ
def Safe (p : Q → ℕ) (d : Q → A → Score I) : ℕ → Score I → Prop
| 0, _ => True
| n+1, x => ∃ q, ∀ a, ∃ y, (∀ i, y i + p q ≤ x i + d q a i) ∧ Safe p d n y

variable {p : Q → ℕ} {d : Q → A → Score I} {x : Score I}

theorem truncate (n m : ℕ) (h : n ≤ m) (s : Safe p d m x) : Safe p d n x := by
  induction n generalizing m x with
  | zero => trivial
  | succ n ih =>
    cases m with
    | zero => omega
    | succ m =>
      obtain ⟨q,hq⟩ := s
      refine ⟨q,fun a => ?_⟩
      obtain ⟨y,hy,sy⟩ := hq a
      exact ⟨y,hy,ih m (by omega) sy⟩

theorem liftScore (n : ℕ) (s : Safe p d n x) {z : Score I} (h : x ≤ z) :
    Safe p d n z := by
  cases n with
  | zero => trivial
  | succ n =>
    obtain ⟨q,hq⟩ := s
    refine ⟨q,fun a => ?_⟩
    obtain ⟨y,hy,sy⟩ := hq a
    exact ⟨y,fun i => (hy i).trans (Nat.add_le_add_right (h i) _),sy⟩

def Wins (p : Q → ℕ) (d : Q → A → Score I) (x : Score I) := ∀ n, Safe p d n x

theorem persistentMove [Finite Q] (w : Wins p d x) :
    ∃ q, ∀ a, ∃ y, (∀ i, y i + p q ≤ x i + d q a i) ∧ Wins p d y := by
  have steps : ∀ n : ℕ, ∃ q, ∀ a, ∃ y : Score I,
      (∀ i, y i + p q ≤ x i + d q a i) ∧ Safe p d n y := fun n => w (n+1)
  choose f hf using steps
  obtain ⟨q,hq⟩ := Finite.exists_infinite_fiber f
  have pick : ∀ n : ℕ, ∃ m, n < m ∧ ∀ a, ∃ y : Score I,
      (∀ i, y i + p q ≤ x i + d q a i) ∧ Safe p d m y := by
    intro n
    obtain ⟨m,hm,lt⟩ := (Set.infinite_coe_iff.mp hq).exists_gt n
    change f m = q at hm
    exact ⟨m,lt,hm ▸ hf m⟩
  refine ⟨q,fun a => ⟨fun i => x i + d q a i - p q,?_,?_⟩⟩
  · obtain ⟨_,_,h⟩ := pick 0
    obtain ⟨_,hy,_⟩ := h a
    intro i
    specialize hy i
    dsimp
    omega
  · intro n
    obtain ⟨m,lt,h⟩ := pick n
    obtain ⟨y,hy,sy⟩ := h a
    apply liftScore n (truncate n m lt.le sy)
    intro i
    specialize hy i
    dsimp
    omega

structure Controller (p : Q → ℕ) (d : Q → A → Score I) (x : Score I) where
  S : Type
  small : Finite S
  start : S
  value : S → Score I
  initial : value start ≤ x
  ask : S → Q
  step : S → A → S
  sound : ∀ s a i, value (step s a) i + p (ask s) ≤ value s i + d (ask s) a i

theorem finiteController [Finite I] [Finite Q] (w : Wins p d x) :
    Nonempty (Controller p d x) := by
  classical
  let T := {v | Wins p d v}
  let M := {v | Minimal (· ∈ T) v}
  have anti : IsAntichain (· ≤ ·) M := by
    intro a ha b hb ne ab
    exact ne (le_antisymm ab (hb.2 ha.1 ab))
  have fin := anti.finite_of_partiallyWellOrderedOn (Set.isPWO_of_wellQuasiOrderedLE M)
  have below : ∀ v ∈ T, ∃ m : M, m.val ≤ v := by
    intro v hv
    obtain ⟨u,hu,mu⟩ := (Set.isPWO_of_wellQuasiOrderedLE T).exists_le_minimal hv
    exact ⟨⟨u,mu⟩,hu⟩
  obtain ⟨start,hs⟩ := below x w
  have moves : ∀ s : M, ∃ q, ∀ a, ∃ t : M, ∀ i,
      t.val i + p q ≤ s.val i + d q a i := by
    intro s
    obtain ⟨q,hq⟩ := persistentMove (p:=p) (d:=d) (x:=s.val) s.property.1
    refine ⟨q,fun a => ?_⟩
    obtain ⟨y,hy,wy⟩ := hq a
    obtain ⟨t,ht⟩ := below y wy
    exact ⟨t,fun i => (Nat.add_le_add_right (ht i) _).trans (hy i)⟩
  choose ask ha using moves
  choose step hstep using ha
  exact ⟨⟨M,fin,start,Subtype.val,hs,ask,step,hstep⟩⟩
end LM09
namespace LM09
variable {I Q A : Type} [DecidableEq A]

structure Table (I Q A : Type) where
  left : I → Q → A
  right : I → Q → A
  price : Q → ℕ
  c : ℕ
  pos : 0 < c
  floorPrice : ∀ q, c ≤ price q

namespace Table
variable (T : Table I Q A)
def bump (f : I → Q → A) (q : Q) (a : A) (x : Score I) : Score I :=
  fun i => x i + if f i q = a then 0 else 1
def gain (q : Q) (a : A) : Score I := fun i =>
  T.c * ((if T.left i q = a then 0 else 1) + (if T.right i q = a then 0 else 1))
def Done (b : ℕ) (x y : Score I) := ∀ i, b < x i ∨ b < y i
inductive Can (b : ℕ) : ℕ → Score I → Score I → Prop
| stop {B x y} : Done b x y → Can b B x y
| ask {B x y} (q : Q) : T.price q ≤ B →
    (∀ a, Can b (B-T.price q) (bump T.left q a x) (bump T.right q a y)) → Can b B x y

variable {T} {b B : ℕ} {x y : Score I}
def Solves (S : Table I Q A) (b B : ℕ) := S.Can b B 0 0
theorem pairFloor (ok : T.Can b B x y) (i : I) (u : x i ≤ b) (v : y i ≤ b) :
    T.c*(2*b+1) ≤ B + T.c*(x i+y i) := by
  induction ok with
  | stop h => specialize h i; omega
  | @ask B x y q paid _ ih =>
    have cheap := T.floorPrice q
    by_cases l : x i < b
    · specialize ih (T.right i q)
      simp only [bump, ite_true, Nat.add_zero] at ih
      split at ih <;> specialize ih (by omega) v <;> nlinarith [Nat.sub_add_cancel paid]
    · by_cases r : y i < b
      · specialize ih (T.left i q)
        simp only [bump, ite_true, Nat.add_zero] at ih
        split at ih <;> specialize ih u (by omega) <;> nlinarith [Nat.sub_add_cancel paid]
      · rw [show x i = b by omega,show y i = b by omega]
        nlinarith

theorem safePrefix (ok : T.Can b B x y) [Nonempty I] (n : ℕ)
    (live : ∀ i, x i+n ≤ b ∧ y i+n ≤ b) (s : Score I)
    (eq : ∀ i, T.c*(2*b+1)+s i = B + T.c*(x i+y i)) :
    Safe T.price T.gain n s := by
  induction n generalizing B x y s with
  | zero => trivial
  | succ n ih =>
    cases ok with
    | stop h =>
      obtain ⟨i⟩ := ‹Nonempty I›
      specialize live i
      specialize h i
      omega
    | ask q paid next =>
      refine ⟨q,fun a => ?_⟩
      let X := bump T.left q a x
      let Y := bump T.right q a y
      have l : ∀ i, X i+n ≤ b ∧ Y i+n ≤ b := by
        intro i
        specialize live i
        simp only [X,Y,bump]
        split_ifs <;> omega
      let z : Score I := fun i => B-T.price q + T.c*(X i+Y i) - T.c*(2*b+1)
      have e : ∀ i, T.c*(2*b+1)+z i = B-T.price q + T.c*(X i+Y i) := by
        intro i
        have ll := l i
        exact Nat.add_sub_of_le (pairFloor (next a) i (show X i ≤ b by omega) (show Y i ≤ b by omega))
      refine ⟨z,?_,ih (next a) l z e⟩
      intro i
      specialize e i
      specialize eq i
      simp only [X,Y,bump] at e
      unfold gain
      nlinarith [Nat.sub_add_cancel paid]

inductive Follows {s : Score I} (P : Controller T.price T.gain s) (b : ℕ) :
    P.S → ℕ → Score I → Score I → Prop
| stop {t B x y} : Done b x y → Follows P b t B x y
| ask {t B x y} : T.price (P.ask t) ≤ B →
    (∀ a, Follows P b (P.step t a) (B-T.price (P.ask t))
      (bump T.left (P.ask t) a x) (bump T.right (P.ask t) a y)) → Follows P b t B x y

theorem followController {s : Score I} (P : Controller T.price T.gain s)
    (t : P.S) (inv : ∀ i, T.c*(2*b+1)+P.value t i ≤ B + T.c*(x i+y i)) :
    Follows P b t B x y := by
  induction B using Nat.strong_induction_on generalizing t x y with
  | ind B ih =>
    by_cases h : Done b x y
    · exact .stop h
    unfold Done at h
    push Not at h
    obtain ⟨i,u,v⟩ := h
    let q := P.ask t
    have paid : T.price q ≤ B := by
      have a := P.sound t (T.left i q) i
      change _ + T.price q ≤ _ + T.gain q (T.left i q) i at a
      simp only [gain,ite_true,Nat.zero_add] at a
      specialize inv i
      split at a <;> nlinarith [Nat.mul_le_mul_left T.c (show x i + y i ≤ 2*b by omega)]
    refine .ask paid (fun a => ih _ (show B-T.price q < B by
      have := T.pos; have := T.floorPrice q; omega) (P.step t a) ?_)
    intro j
    specialize inv j
    have step := P.sound t a j
    change _ + T.price q ≤ _ + T.gain q a j at step
    unfold gain at step
    unfold bump
    nlinarith [Nat.sub_add_cancel paid]
theorem useController {s : Score I} (P : Controller T.price T.gain s)
    (t : P.S) (inv : ∀ i, T.c*(2*b+1)+P.value t i ≤ B + T.c*(x i+y i)) :
    T.Can b B x y := by
  have h := followController P t inv
  clear inv
  induction h with
  | stop done => exact .stop done
  | ask paid _ ih => exact .ask _ paid ih

theorem uniformPolicy {k : ℕ} (P : Controller T.price T.gain (fun _ => k)) (b : ℕ) :
    Follows P b P.start (T.c*(2*b+1)+k) 0 0 := by
  apply followController
  intro i
  have h : P.value P.start i ≤ k := P.initial i
  simp [h]
end Table
end LM09
namespace Four36
open LM09
set_option maxHeartbeats 8000000
def row : Fin 4 → Fin 6 → Fin 4 := ![![0, 0, 0, 0, 0, 0], ![0, 1, 1, 1, 1, 1], ![2, 0, 2, 1, 2, 2], ![3, 3, 0, 3, 1, 2]]
def l : Fin 6 → Fin 4 := ![0, 0, 0, 1, 1, 2]
def r : Fin 6 → Fin 4 := ![1, 2, 3, 2, 3, 3]
def T : Table (Fin 6) (Fin 6) (Fin 4) where
  left i := row (l i)
  right i := row (r i)
  price _ := 1
  c := 1
  pos := by decide
  floorPrice _ := le_rfl
def val : Fin 10 → Fin 6 → ℕ := ![![0, 0, 1, 0, 1, 1], ![0, 0, 0, 1, 1, 1], ![0, 0, 1, 1, 1, 1], ![0, 1, 1, 0, 1, 1], ![0, 1, 0, 1, 1, 1], ![0, 1, 1, 1, 1, 1], ![1, 0, 1, 0, 1, 1], ![1, 0, 1, 1, 1, 1], ![1, 1, 0, 1, 1, 1], ![1, 1, 1, 1, 1, 1]]
def ask : Fin 10 → Fin 6 := ![2, 3, 2, 1, 1, 1, 0, 0, 0, 0]
def step : Fin 10 → Fin 4 → Fin 10 := ![![1, 3, 6, 1], ![1, 0, 1, 8], ![1, 5, 7, 1], ![0, 3, 0, 9], ![1, 5, 1, 8], ![2, 5, 2, 9], ![0, 0, 6, 9], ![2, 2, 7, 9], ![4, 4, 9, 8], ![5, 5, 9, 9]]
def start : Fin 10 := 9

theorem allPairs : ∀ u v : Fin 4, u < v → ∃ i, l i = u ∧ r i = v := by decide +kernel
theorem transitions : ∀ s a i,
    val (step s a) i + T.price (ask s) ≤ val s i + T.gain (ask s) a i := by decide +kernel
def machine : Controller T.price T.gain (fun _ => 1) where
  S := Fin 10
  small := inferInstance
  start := start
  value := val
  initial := by intro i; exact (by decide +kernel : ∀ j, val start j ≤ 1) i
  ask := ask
  step := step
  sound := transitions
theorem upper (b : ℕ) : T.Solves b (2*b+2) := by
  apply Table.useController machine machine.start
  intro i
  have h : machine.value machine.start i ≤ 1 := machine.initial i
  change 1*(2*b+1)+machine.value machine.start i ≤ 2*b+2+1*(0+0)
  omega
theorem collision : ∀ j, T.left j j = T.right j j := by decide +kernel
theorem lower (b B : ℕ) (h : T.Solves b B) : 2*b+2 ≤ B := by
  cases h with
  | stop done =>
    have z := done 0
    simp at z
  | ask j paid sub =>
    have h1 := Table.pairFloor (sub (T.left j j)) j
    simp only [Table.bump, ← collision j, ite_true, Nat.add_zero, Pi.zero_apply] at h1
    specialize h1 (Nat.zero_le b) (Nat.zero_le b)
    change 1 ≤ B at paid
    change 1*(2*b+1) ≤ B-1+1*(0+0) at h1
    omega
theorem exactPrice (b : ℕ) : IsLeast {B | T.Solves b B} (2*b+2) :=
  ⟨upper b,fun B h => lower b B h⟩
#print axioms exactPrice
#print axioms allPairs
end Four36

-- Rationalizing the subtraction preserves the exact value.
theorem stable (a b : ℝ) (h : a+b ≠ 0) :
    a-b = (a^2-b^2)/(a+b) := by
  apply (eq_div_iff h).2
  ring

-- A local check on each integer root receipt implies uniqueness.
theorem uniqueFloorRoot (x a b : ℕ)
    (ha : a^2 ≤ x) (ha' : x < (a+1)^2)
    (hb : b^2 ≤ x) (hb' : x < (b+1)^2) : a = b := by
  rcases lt_trichotomy a b with hab|hab|hab
  · exact False.elim ((not_lt_of_ge ((Nat.pow_le_pow_left hab 2).trans hb)) ha')
  · exact hab
  · exact False.elim ((not_lt_of_ge ((Nat.pow_le_pow_left hab 2).trans ha)) hb')
#print axioms stable
#print axioms uniqueFloorRoot

-- Each of the six sensor types hides one pair. A schedule of length k
-- allocates k collisions. Each pair must differ at least 2*b+1 times.
def FixedOK (b k : ℕ) : Prop :=
  ∃ a c d e f g : ℕ, a+c+d+e+f+g = k ∧
   a+2*b+1 ≤ k ∧ c+2*b+1 ≤ k ∧ d+2*b+1 ≤ k ∧
   e+2*b+1 ≤ k ∧ f+2*b+1 ≤ k ∧ g+2*b+1 ≤ k

theorem fixedPrice (b : ℕ) :
    IsLeast {k | FixedOK b k} ((6*(2*b+1)+4)/5) := by
  constructor
  · let k := (6*(2*b+1)+4)/5
    change FixedOK b k
    refine ⟨k/6,(k+1)/6,(k+2)/6,(k+3)/6,(k+4)/6,(k+5)/6,?_⟩
    dsimp [k]
    have r : b % 5 < 5 := Nat.mod_lt _ (by decide)
    interval_cases h : b % 5 <;> omega
  · intro k hk
    obtain ⟨a,c,d,e,f,g,h⟩ := hk
    omega

theorem strictAdaptive (b : ℕ) (h : 3 ≤ b) :
    2*b+2 < (6*(2*b+1)+4)/5 := by omega
#print axioms fixedPrice
#print axioms strictAdaptive
