-- LM14 / Parent0.lean
namespace LM14
-- Availability is computed on a trusted projection.
namespace Consensus
variable {R : Type} (r : R)
def pick (f : R → Bool) : List R → Option R
 | [] => none
 | x :: xs => if f x then some x else pick f xs

def agrees (admit : List R → Prop) (f : R → Bool) (x : R) : Prop :=
 ∀ p, admit p → pick f p = some x

def lesson (r : R) (p : List R) : Prop :=
 pick (fun _ => true) p = some r

-- Positive actions iff every surviving list emits the same route.
theorem one (f : R → Bool) (x : R) :
 agrees (lesson r) f x ↔ f r = true ∧ r = x := by
 constructor
 · intro h
   have t := h [r] (by simp [lesson,pick])
   cases hr : f r <;> simp [pick,hr] at t
   exact ⟨rfl,t⟩
 · rintro ⟨hr,rfl⟩ p hp
   cases p with
   | nil => simp [lesson,pick] at hp
   | cons y ys =>
     simp [lesson,pick] at hp
     simp [pick,hp,hr]

theorem zero (f : R → Bool) (x : R) :
 ¬ agrees (fun _ => True) f x := by
 intro h
 have t := h [] trivial
 simp [pick] at t

-- Any unseen competitor can defeat the desired positive answer.
theorem hidden (u : R) (hne : u ≠ r) (g : R → Bool)
 (h : g u = false) (k : g r = true) :
 ¬ agrees (fun p => pick g p = some r) (fun _ => true) r := by
 intro a
 have t := a [u,r] (by simp [pick,h,k])
 simp [pick,hne] at t
end Consensus
end LM14

-- LM14 / Parent1.lean
namespace LM14
namespace Diagnostic
-- Four labels. p = named pair present, d = direct loss present,
-- e = alternative scalar witness plus vector present.
inductive Label where
 | pair | loss | other | clarify
 deriving DecidableEq
open Label
def action (p d e : Bool) : Label → Nat
 | pair => if p then 2 else 0
 | loss => if d || p || e then 2 else 0
 | other => 1
 | clarify => 0

def probe (l : Label) := (action true false false l, action false true false l)
theorem distinguish (x y : Label) (h : probe x = probe y) : x = y := by
 cases x <;> cases y <;> revert h <;> decide

theorem collision (p d e : Bool) :
 (action p d e pair = action p d e clarify) ∨
 (action p d e pair = action p d e loss) := by
 cases p <;> cases d <;> cases e <;> decide

-- The only way to separate pair from clarify is a present pair.
-- Loss must also have a witness without that pair to separate from pair.
theorem need_both (p d e q f g : Bool)
 (hp : (action p d e pair, action q f g pair) ≠
       (action p d e clarify, action q f g clarify))
 (hl : (action p d e pair, action q f g pair) ≠
       (action p d e loss, action q f g loss)) :
 (p && !q && (f || g) || q && !p && (d || e)) = true := by
 revert hp hl
 revert p d e q f g
 decide

def trace7 : Label → Nat
 | loss => 3
 | l => action true true false l
theorem trace_distinguish (x y : Label) (h : trace7 x = trace7 y) : x = y := by
 cases x <;> cases y <;> revert h <;> decide
end Diagnostic
end LM14

-- LM14 / Parent2.lean
namespace LM14
namespace Fiber
-- Assumes no direct loss. vSeen, sSeen indicate supplied orders.
def possible (n v s : Nat) (vSeen sSeen : Bool) (y : Nat) : Prop :=
  ∃ a b : Nat, b ≤ a ∧ a ≤ n ∧ (vSeen = true → a = v) ∧
    (sSeen = true → b = s) ∧ a - b = y

theorem interval (n v s y : Nat) (hs : s ≤ v) (hv : v ≤ n)
    (p q : Bool) :
    possible n v s p q y ↔
    (if p && q then y = v - s else y ≤ (if p then v else if q then n - s else n)) := by
  cases p <;> cases q <;> simp [possible]
  · constructor
    · rintro ⟨a,b,h,k,rfl⟩
      omega
    · intro hy
      exact ⟨y,0,by omega,hy,by omega⟩
  · constructor
    · rintro ⟨a,b,h,k,rfl,rfl⟩
      omega
    · intro hy
      exact ⟨s+y,s,by omega,by omega,rfl,by omega⟩
  · constructor
    · rintro ⟨a,b,h,k,rfl,rfl⟩
      omega
    · intro hy
      exact ⟨v,v-y,by omega,hv,rfl,by omega⟩
  · constructor
    · rintro ⟨a,b,h,k,rfl,rfl,rfl⟩
      rfl
    · intro hy
      exact ⟨v,s,hs,hv,rfl,rfl,hy.symm⟩

-- Each fixed-loss slice embeds into the zero-loss slice, preserving
-- operator order and the observed one of v, s.
def collapse (sSeen : Bool) (v s : Nat) := if sSeen then s else v
theorem preserve (p q : Bool) (hp : ¬ (p = true ∧ q = true))
    (m v s : Nat) (hs : s ≤ v) (hv : v ≤ m) :
    collapse q v s ≤ m ∧ (p = true → collapse q v s = v) ∧
    (q = true → collapse q v s = s) := by
  cases p <;> cases q <;> simp_all [collapse] <;> omega

theorem slice_injective (q : Bool) (v s a b : Nat)
    (hs : s ≤ v) (hb : b ≤ a) (hy : v - s = a - b)
    (he : collapse q v s = collapse q a b) : v = a ∧ s = b := by
  cases q <;> simp [collapse] at he <;> omega
end Fiber
end LM14

-- LM14 / Parent3.lean
namespace LM14
namespace Erasure
abbrev Word4 := Int × Int × Int × Int
def trits : List Int := [-1,0,1]
def words : List Word4 := trits.flatMap fun a => trits.flatMap fun b =>
  trits.flatMap fun c => trits.map fun d => (a,b,c,d)
def miss (v target : Int) : Nat := if (v-target).natAbs ≤ 1 then 0 else 1
def score (four : Bool) (w : Word4) : Nat :=
  let (a,b,c,d) := w
  if four then
    miss (27*a-9*b-3*c-d) 30 + miss (27*b-9*c-3*d+a) 999 + miss (27*c-9*d+3*a+b) (-34)
  else
    let z := 3*c+d
    miss (27*a-9*b-z) 30 + miss (27*b-3*z+a) 999 + miss (9*z+3*a+b) (-34)
def solutions (m : Bool) := words.filter (fun w => score m w ≤ 1)
def counts (m : Bool) := [0,1,2,3].map fun k => ((words.map (score m)).filter (· == k)).length
set_option maxHeartbeats 4000000
set_option maxRecDepth 10000
theorem fourSolutions : solutions true = [(1,0,-1,1)] := by decide +kernel
theorem threeSolutions : solutions false = [(1,0,-1,-1)] := by decide +kernel
theorem fourCounts : counts true = [0,1,4,76] := by decide +kernel
theorem threeCounts : counts false = [0,1,4,76] := by decide +kernel
theorem noDecoder : ¬ ∃ f : List Nat → List Word4, ∀ m, f (counts m) = solutions m := by
  rintro ⟨f,h⟩
  have h1 := h true
  have h2 := h false
  rw [fourCounts, fourSolutions] at h1
  rw [threeCounts, threeSolutions, h1] at h2
  contradiction
end Erasure
end LM14

