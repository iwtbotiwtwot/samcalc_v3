import DuckFinite
import Mathlib.Tactic

-- LM13 / A.lean
namespace LM13
abbrev Stage := Fin 3
def coef (s : Stage) : ℤ := if s = 1 then -2 else 1
def num (s : Stage) (a b : ℤ) : ℤ :=
  coef s * a^3 + 3*b*(if s = 0 then 0 else if s = 1 then a^2 else a*(b-a))
theorem cube_cancel_three {a c : ℤ} {j : ℕ} (hc : ¬ 3 ∣ c)
    (h : 3 * 3^j ∣ a^3 - c^3) : (3:ℤ)^j ∣ a-c := by
  have h3 : 3 ∣ (a-c)^3 := by
    obtain ⟨z,hz⟩ := h
    exact ⟨3^j*z-a^2*c+a*c^2, by linear_combination hz⟩
  obtain ⟨t,ht⟩ := Int.prime_three.dvd_of_dvd_pow h3
  have ha : a=c+3*t := by omega
  have hn : ¬3 ∣ c^2+3*c*t+3*t^2 := by
    rintro ⟨k,hk⟩
    exact hc (Int.prime_three.dvd_of_dvd_pow (show 3 ∣ c^2 from
      ⟨k-c*t-t^2,by linear_combination hk⟩))
  apply ((Int.prime_three.coprime_iff_not_dvd.mpr hn).pow_left (m:=j)).dvd_of_dvd_mul_right
  apply Int.dvd_of_mul_dvd_mul_left (by decide : (3:ℤ) ≠ 0)
  convert h using 1
  rw [ha]; ring

private theorem tags (s t : Stage) (a c : ZMod 9)
    (ha : a^3 ≠ 0) (hc : c^3 ≠ 0)
    (e : (coef s : ZMod 9)*a^3 = (coef t : ZMod 9)*c^3) : coef s = coef t := by
  revert s t a c; decide +kernel

theorem recoverNum {a c b : ℤ} {s t : Stage} {j : ℕ}
    (hb : b=3^j) (h3 : 3 ∣ b) (ha : ¬ 3 ∣ a) (hc : ¬3 ∣ c)
    (pa : 0<a) (pc : 0<c) (la : a<b) (lc : c<b)
    (h : num s a b = num t c b) : a=c ∧ s=t := by
  have sub (i : Stage) (x : ℤ) : 3*b ∣ num i x b - coef i*x^3 := by
    unfold num; rw [add_sub_cancel_left]; exact dvd_mul_right _ _
  have h9 (i : Stage) (x : ℤ) : (num i x b : ZMod 9) = (coef i : ZMod 9)*(x : ZMod 9)^3 := by
    have d : (9:ℤ) ∣ num i x b - coef i*x^3 := dvd_trans
      (by obtain ⟨k,hk⟩ := h3; exact ⟨k,by rw [hk];ring⟩) (sub i x)
    have z := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).mpr d
    push_cast at z;exact sub_eq_zero.mp z
  have nz (x : ℤ) (hx : ¬3 ∣ x) : (x : ZMod 9)^3 ≠ 0 := by
    intro he; rw [← Int.cast_pow] at he
    have d := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).mp he
    exact hx (Int.prime_three.dvd_of_dvd_pow (dvd_trans (by norm_num : (3:ℤ) ∣ 9) d))
  have eq := tags s t _ _ (nz a ha) (nz c hc) (by rw [← h9, ← h9, h])
  have d := dvd_sub (sub t c) (sub s a)
  rw [h,← eq,sub_sub_sub_cancel_left,← mul_sub] at d
  have cop : IsCoprime (3*b) (coef s) := by
    rw [hb,←pow_succ']; apply IsCoprime.pow_left
    apply Int.prime_three.coprime_iff_not_dvd.mpr
    unfold coef;split <;> norm_num
  have hd : b ∣ a-c := by
    have q := cop.dvd_of_dvd_mul_left d
    rw [hb] at q ⊢; exact cube_cancel_three hc q
  have ac : a=c := sub_eq_zero.mp (Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd (by omega))
  refine ⟨ac,?_⟩
  subst c
  have gap : 0 < 3*b*(a*(b-a)) := mul_pos (mul_pos (by decide) (lt_trans pa la)) (mul_pos pa (sub_pos.mpr la))
  fin_cases s <;> fin_cases t <;> norm_num [num,coef] at * <;> omega

@[ext] structure State where
  a : ℤ
  k : ℕ
  hk : 0 < k
  pos : 0 < a
  lt : a < 3^k
  unit : ¬3 ∣ a

theorem State.mult (p : State) : (3:ℤ) ∣ 3^p.k := dvd_pow_self _ p.hk.ne'

theorem interior (s : Stage) {a b : ℤ} (pa : 0<a) (la : a<b) :
    0 < num s a b ∧ num s a b < b^3 := by
  have d := sub_pos.mpr la
  have pb := pa.trans la
  have lo : 0 < a^2 * (3*b-2*a) := mul_pos (by positivity) (by omega)
  have hi : 0 < (b-a)^2*(b+2*a) := by positivity
  have q : 0 < (b-a)^3 := by positivity
  have g : 0 < a^3+3*b*(a*(b-a)) := by positivity
  have z := pow_lt_pow_left₀ la pa.le (by decide : 3 ≠ 0)
  fin_cases s <;> norm_num [coef,num] <;> constructor <;> first | positivity | linarith

def step (s : Stage) (p : State) : State where
  a := num s p.a (3^p.k)
  k := p.k*3
  hk := Nat.mul_pos p.hk (by decide)
  pos := (interior s p.pos p.lt).1
  lt := by rw [pow_mul];exact (interior s p.pos p.lt).2
  unit := by
    intro h
    unfold num at h
    have h' := (dvd_add_left (dvd_mul_of_dvd_left (dvd_mul_right (3:ℤ) (3^p.k)) _)).mp h
    rcases Int.prime_three.dvd_or_dvd h' with hc|ha
    · unfold coef at hc;split at hc <;> norm_num at hc
    · exact p.unit (Int.prime_three.dvd_of_dvd_pow ha)

def value (p : State) : ℚ := p.a / (3:ℚ)^p.k
theorem value_step (s : Stage) (p : State) :
    value (step s p) = match s with
    | 0 => (value p)^3
    | 1 => (value p)^2*(3-2*value p)
    | _ => 1-(1-value p)^3 := by
  fin_cases s <;> simp [value,step,num,coef,pow_mul] <;> field_simp <;> ring

theorem unique_den {p q : State} (h : value p = value q) : p.k ≤ q.k := by
  by_contra! lt
  have e := (div_eq_div_iff (by positivity : (3:ℚ)^p.k ≠ 0)
    (by positivity : (3:ℚ)^q.k ≠ 0)).mp h
  have g : p.a * 3^q.k = q.a * 3^p.k := by exact_mod_cast e
  obtain ⟨n, hn⟩ := Nat.exists_eq_add_of_le lt.le
  rw [hn,pow_add,mul_comm (3^q.k),←mul_assoc] at g
  have x := mul_right_cancel₀ (by positivity : (3:ℤ)^q.k ≠ 0) g
  exact p.unit (x.symm ▸ (dvd_mul_of_dvd_right (dvd_pow_self (3:ℤ) (show n ≠ 0 by omega)) q.a) : (3:ℤ) ∣ p.a)

theorem value_injective : Function.Injective value := by
  intro p q h
  have e := le_antisymm (unique_den h) (unique_den h.symm)
  unfold value at h
  rw [e] at h
  have z := (div_left_inj₀ (by positivity : (3:ℚ)^q.k ≠ 0)).mp h
  exact State.ext (by exact_mod_cast z) e

def run (p : State) : List Stage → State
  | [] => p
  | s::w => step s (run p w)

theorem growth (p : State) (w : List Stage) : (run p w).k = p.k*3^w.length := by
  induction w with
  | nil => simp [run]
  | cons s w ih => simp [run,step,ih,pow_succ,mul_assoc]

theorem recover (p : State) (w v : List Stage) (h : run p w = run p v) : w=v := by
  have len : w.length = v.length := by
    have e := congrArg State.k h
    rw [growth,growth] at e
    exact (pow_right_strictMono₀ (by decide : 1 < (3:ℕ))).injective (Nat.eq_of_mul_eq_mul_left p.hk e)
  induction w generalizing v with
  | nil => simpa using len.symm
  | cons s w ih =>
    cases v with
    | nil => simp at len
    | cons t v =>
      have e : (run p w).k = (run p v).k := by simp [growth,show w.length=v.length by simpa using len]
      have x := congrArg State.a h
      change num s _ (3^(run p w).k) = num t _ (3^(run p v).k) at x
      rw [← e] at x
      have L := (run p v).lt
      rw [← e] at L
      obtain ⟨ac,st⟩ := recoverNum rfl (run p w).mult (run p w).unit (run p v).unit
        (run p w).pos (run p v).pos (run p w).lt L x
      exact congrArg₂ List.cons st (ih v (State.ext ac e) (by simpa using len))

theorem program_injective (p : State) :
    Function.Injective (fun w : List Stage => value (run p w.reverse)) := by
  intro w v h
  exact List.reverse_injective (recover p _ _ (value_injective h))
end LM13

-- LM13 / B.lean
namespace LM13
def Sufficient {X Y Z : Type} (o : X → Y) (f : X → Z) : Prop :=
  ∀ x y, o x = o y → f x = f y

theorem factor_iff {X Y Z : Type} [Inhabited Z] (o : X → Y) (f : X → Z) :
    (∃ g : Y → Z, f = g ∘ o) ↔ Sufficient o f := by
  classical
  constructor
  · rintro ⟨g,rfl⟩ x y e; exact congrArg g e
  · intro h
    refine ⟨fun y => if a : ∃ x, o x = y then f a.choose else default, ?_⟩
    funext x
    simp only [Function.comp_apply, dite_eq_left (show ∃ z, o z = o x from ⟨x,rfl⟩)]
    exact h _ _ (Exists.choose_spec (show ∃ z, o z = o x from ⟨x,rfl⟩)).symm

theorem collision {X Y Z : Type} {o : X → Y} {f : X → Z} {x y : X}
    (e : o x = o y) (d : f x ≠ f y) (g : Y → Z) :
    g (o x) ≠ f x ∨ g (o y) ≠ f y := by
  by_contra! h; exact d (h.1.symm.trans ((congrArg g e).trans h.2))

theorem cache_safe {X Y Z I : Type} (o : X → Y) (f : I → X → Z) (g : I → Y → Z)
    (ok : ∀ i x, g i (o x) = f i x) (i : I) : Sufficient o (f i) := by
  intro x y e; rw [← ok i x, ← ok i y,e]
end LM13

-- LM13 / C.lean
namespace LM13
def Teaches {H X Y : Type} (f : H → X → Y) (h : H) (s : Set X) :=
  ∀ g, (∀ x ∈ s, f g x = f h x) → g=h

theorem teaching_iff {H X Y : Type} (f : H → X → Y) (h : H) (s : Set X) :
    Teaches f h s ↔ ∀ g, g ≠ h → ∃ x ∈ s, f g x ≠ f h x := by
  constructor
  · intro a g ne; by_contra! k; exact ne (a g k)
  · intro a g k; by_contra ne; obtain ⟨x,hx,d⟩ := a g ne; exact d (k x hx)

abbrev Policy := Fin 6 × Bool × Bool × Bool × Bool
def ideal : Policy := (0,true,true,true,true)
def digitsPair : Fin 6 → Fin 3 × Fin 3 :=
  ![(0,1),(0,2),(1,0),(1,2),(2,0),(2,1)]
def positive (p : Policy) : List (Fin 3) :=
  let (m,r,d,_,_) := p
  let (a,b) := digitsPair m
  let w := if d then [a,a] else [a]
  if r then b::w else w ++ [b]
theorem policy_count : Fintype.card Policy = 96 := by simp [Policy]
theorem positive_unique (m : Fin 6) (r d : Bool) :
    positive (m,r,d,true,true) = [1,0,0] ↔ m=0 ∧ r=true ∧ d=true := by
  revert m r d; decide +kernel

-- Three pure lessons. On a failed control, execution replaces refusal.
def lesson (p : Policy) (i : Fin 3) : Option (List (Fin 3)) :=
  if i=0 then some (positive p) else if i=1 then
    (if p.2.2.2.1 then none else some [2,1,0])
  else (if p.2.2.2.2 then none else some [(digitsPair p.1).1])

theorem three_lessons (s : Set (Fin 3)) : Teaches lesson ideal s ↔ s = Set.univ := by
  constructor
  · intro H
    have need (i : Fin 3) (q : Policy) (n : q ≠ ideal)
        (a : ∀ j, j ≠ i → lesson q j = lesson ideal j) : i ∈ s := by
      by_contra h
      exact n (H q fun j hj => a j (by rintro rfl; contradiction))
    apply Set.eq_univ_of_forall
    intro i; fin_cases i
    · exact need 0 (1,true,true,true,true) (by decide) (by decide)
    · exact need 1 (0,true,true,false,true) (by decide) (by decide)
    · exact need 2 (0,true,true,true,false) (by decide) (by decide)
  · rintro rfl ⟨m,r,d,b,a⟩ h
    have u := h 1 trivial
    have v := h 2 trivial
    have w := h 0 trivial
    cases b <;> cases a <;> simp [lesson,ideal] at u v
    have k := (positive_unique m r d).mp (Option.some.inj w)
    simp [ideal,k.1,k.2.1,k.2.2]

-- Distinct witnesses are necessary even with a larger lesson pool.
theorem witness_bound {H X Y : Type} [DecidableEq X] (f : H → X → Y) (h : H)
    (s : Finset X) (t : Teaches f h s) (g : Fin 3 → H) (diff : ∀ i, g i ≠ h)
    (disjoint : ∀ i j x, f (g i) x ≠ f h x → f (g j) x ≠ f h x → i=j) :
    3 ≤ s.card := by
  have e (i) := (teaching_iff f h s).mp t _ (diff i)
  choose x hx d using e
  let a : Fin 3 → ↥s := fun i => ⟨x i,hx i⟩
  have inj : Function.Injective a := by
    intro i j eq
    have k : x i=x j := congrArg Subtype.val eq
    exact disjoint i j (x j) (k ▸ d i) (d j)
  simpa using Fintype.card_le_of_injective a inj
-- Pure controls with a valid start. 0 = execute, 1 = cancel, 2 = choice.
-- A disagreement among survivors defaults to clarification.
def agrees (s : Set (Fin 3)) (p : Policy) :=
  ∀ i ∈ s, lesson p i = lesson ideal i
def unanimous (s : Set (Fin 3)) (i : Fin 3) :=
  ∀ p, agrees s p → lesson p i = lesson ideal i

theorem two_with_default (s : Set (Fin 3)) :
    (unanimous s 0 ∧ unanimous s 1) ↔ 0 ∈ s ∧ 1 ∈ s := by
  have need (i : Fin 3) (q : Policy) (bad : lesson q i ≠ lesson ideal i)
      (a : ∀ j, j ≠ i → lesson q j = lesson ideal j) (h : unanimous s i) : i ∈ s := by
    by_contra n
    exact bad (h q fun j hj => a j (by rintro rfl; contradiction))
  exact ⟨fun h => ⟨need 0 (1,true,true,true,true) (by decide) (by decide) h.1,
    need 1 (0,true,true,false,true) (by decide) (by decide) h.2⟩,
    fun h => ⟨fun _ a => a 0 h.1,fun _ a => a 1 h.2⟩⟩

theorem choice_unresolved : ¬ unanimous {0,1} 2 := by
  intro h
  have k := h (0,true,true,true,false) (by simp [agrees,lesson,ideal,positive])
  exact (by decide : lesson (0,true,true,true,false) 2 ≠ lesson ideal 2) k
end LM13

-- LM13 / D.lean
namespace LM13
-- m = operator, d = start, h = readout. Fields 4..7 are scalar order
-- or exact reconstructions thereof (Hankel rank, weight count, sample rank).
abbrev Mask := Finset (Fin 8)
structure Orders where
  m : ℕ
  d : ℕ
  h : ℕ
  hd : d ≤ m
  hh : h ≤ d
def loss (p : Orders) := p.d - p.h
def field (p : Orders) : Fin 8 → ℕ :=
  ![loss p,p.d,p.m,p.m-p.d,p.h,p.h,p.h,p.h]
def view (s : Mask) (p : Orders) (i : ↥s) := field p i.val
def routes : List Mask := [{0},{1,4},{1,5},{1,6},{1,7},{2,3,4},{2,3,5},{2,3,6},{2,3,7}]
theorem antichain : routes.length = 9 ∧ routes.Nodup ∧
    ∀ a ∈ routes, ∀ b ∈ routes, a ⊆ b → a=b := by
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem frontier (s : Mask) :
    Sufficient (view s) loss ↔ ∃ r ∈ routes, r ⊆ s := by
  constructor
  · intro good
    have need (x y : Orders) (neq : loss x ≠ loss y) : ∃ i ∈ s, field x i ≠ field y i := by
      by_contra! h
      exact neq (good x y (funext fun i => h i.val i.property))
    by_cases z : 0 ∈ s
    · exact ⟨{0},by decide,by simpa⟩
    have a := need ⟨2,2,2,by decide,by decide⟩ ⟨2,2,1,by decide,by decide⟩ (by decide)
    have b := need ⟨2,1,0,by decide,by decide⟩ ⟨2,2,0,by decide,by decide⟩ (by decide)
    have c := need ⟨1,1,0,by decide,by decide⟩ ⟨2,2,0,by decide,by decide⟩ (by decide)
    have scalar : 4 ∈ s ∨ 5 ∈ s ∨ 6 ∈ s ∨ 7 ∈ s := by
      obtain ⟨i,hi,ne⟩ := a
      fin_cases i <;> simp [field] at ne hi <;> tauto
    have left : 1 ∈ s ∨ 3 ∈ s := by
      obtain ⟨i,hi,ne⟩ := b
      fin_cases i <;> simp [field] at ne hi <;> tauto
    have right : 1 ∈ s ∨ 2 ∈ s := by
      obtain ⟨i,hi,ne⟩ := c
      fin_cases i <;> simp [field] at ne hi <;> tauto
    simp [routes,Finset.insert_subset_iff]; tauto
  · rintro ⟨r,hr,hs⟩ x y e
    have get (i : Fin 8) (hi : i ∈ r) : field x i = field y i :=
      congrFun e ⟨i,hs hi⟩
    have xd := x.hd
    have yd := y.hd
    simp [routes] at hr
    rcases hr with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
      simp [field,loss] at get ⊢ <;> omega

theorem minimal_routes (s : Mask) :
    (Sufficient (view s) loss ∧ ∀ t : Mask, t ⊆ s → Sufficient (view t) loss → t=s)
      ↔ s ∈ routes := by
  constructor
  · rintro ⟨h,m⟩
    obtain ⟨a,ha,hs⟩ := (frontier s).mp h
    rwa [← m a hs ((frontier a).mpr ⟨a,ha,by rfl⟩)]
  · intro h
    refine ⟨(frontier s).mpr ⟨s,h,by rfl⟩,?_⟩
    intro t ht hgood
    obtain ⟨a,ha,hs⟩ := (frontier t).mp hgood
    have eq := antichain.2.2 a ha s h (hs.trans ht)
    exact Finset.Subset.antisymm ht (eq ▸ hs)
-- Additional raw data cannot defeat the lower bound if it preserves
-- the three witness collisions whenever the normalized view ties.
def Witnesses : List (Orders × Orders) :=
  [(⟨2,2,2,by decide,by decide⟩,⟨2,2,1,by decide,by decide⟩),
   (⟨2,1,0,by decide,by decide⟩,⟨2,2,0,by decide,by decide⟩),
   (⟨1,1,0,by decide,by decide⟩,⟨2,2,0,by decide,by decide⟩)]

set_option maxHeartbeats 1500000 in
theorem raw_frontier {X Y : Type} (s : Mask) (raw : X → Y) (orders : X → Orders)
    (extract : ∀ x y, raw x = raw y → view s (orders x) = view s (orders y))
    (ties : ∀ w ∈ Witnesses, view s w.1 = view s w.2 →
      ∃ x y, raw x = raw y ∧ orders x = w.1 ∧ orders y = w.2) :
    Sufficient raw (loss ∘ orders) ↔ ∃ r ∈ routes, r ⊆ s := by
  constructor
  · intro good
    have need (x y : Orders) (mem : (x,y) ∈ Witnesses) (neq : loss x ≠ loss y) :
        ∃ i ∈ s, field x i ≠ field y i := by
      by_contra! h
      obtain ⟨i,j,e,l,r⟩ := ties (x,y) mem (funext fun z => h z.val z.property)
      exact neq (by simpa [Function.comp_apply,l,r] using good i j e)
    by_cases z : 0 ∈ s
    · exact ⟨{0},by decide,by simpa⟩
    have a := need ⟨2,2,2,by decide,by decide⟩ ⟨2,2,1,by decide,by decide⟩ (by simp [Witnesses]) (by decide)
    have b := need ⟨2,1,0,by decide,by decide⟩ ⟨2,2,0,by decide,by decide⟩ (by simp [Witnesses]) (by decide)
    have c := need ⟨1,1,0,by decide,by decide⟩ ⟨2,2,0,by decide,by decide⟩ (by simp [Witnesses]) (by decide)
    have scalar : 4 ∈ s ∨ 5 ∈ s ∨ 6 ∈ s ∨ 7 ∈ s := by
      obtain ⟨i,hi,ne⟩ := a
      fin_cases i <;> simp [field] at ne hi <;> tauto
    have left : 1 ∈ s ∨ 3 ∈ s := by
      obtain ⟨i,hi,ne⟩ := b
      fin_cases i <;> simp [field] at ne hi <;> tauto
    have right : 1 ∈ s ∨ 2 ∈ s := by
      obtain ⟨i,hi,ne⟩ := c
      fin_cases i <;> simp [field] at ne hi <;> tauto
    simp [routes,Finset.insert_subset_iff]; tauto
  · intro h x y e
    exact (frontier s).mpr h _ _ (extract x y e)
end LM13

-- LM13 / E.lean
namespace LM13
def Encodes {X Y : Type} (f : X → Y) (bits : ℕ) : Prop :=
  ∃ enc : X → (Fin bits → Bool), ∃ dec : (Fin bits → Bool) → Y, ∀ x, dec (enc x) = f x

theorem fixed_width {X Y : Type} [Fintype X] [Inhabited Y] (f : X → Y)
    (inj : Function.Injective f) (b : ℕ) :
    Encodes f b ↔ Fintype.card X ≤ 2^b := by
  classical
  constructor
  · rintro ⟨e,d,h⟩
    have hi : Function.Injective e := fun x y eq => inj (by rw [←h x, ←h y, eq])
    simpa [Fintype.card_fun] using Fintype.card_le_of_injective e hi
  · intro h
    obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le
      (show Fintype.card X ≤ Fintype.card (Fin b → Bool) by simpa [Fintype.card_fun])
    obtain ⟨d,hd⟩ := (factor_iff e f).mpr (fun _ _ eq => congrArg f (e.injective eq))
    exact ⟨e,d,fun x => (congrFun hd x).symm⟩

def outcome (p : State) (n : ℕ) (w : Fin n → Stage) :=
  value (run p (List.ofFn w).reverse)
theorem stage_budget (p : State) (n b : ℕ) :
    Encodes (outcome p n) b ↔ 3^n ≤ 2^b := by
  have hi : Function.Injective (outcome p n) := by
    intro x y eq
    exact List.ofFn_injective (program_injective p   eq)
  simpa [Stage,Fintype.card_fun] using fixed_width _ hi b

def third : State := ⟨1,1,by decide,by decide,by decide,by decide⟩
theorem eight_stages : Encodes (outcome third 8) 13 ∧ ¬ Encodes (outcome third 8) 12 := by
  rw [stage_budget,stage_budget];decide
theorem six_orders (f : Equiv.Perm (Fin 3) → ℚ) (h : Function.Injective f) :
    Encodes f 3 ∧ ¬ Encodes f 2 := by
  rw [fixed_width f h, fixed_width f h, Fintype.card_perm, Fintype.card_fin]
  decide
theorem no_uniform_budget (p : State) (b : ℕ) : ¬ Encodes (outcome p (b+1)) b := by
  rw [stage_budget,not_le,pow_succ]
  have h := Nat.pow_le_pow_left (by decide : 2 ≤ 3) b
  have z : 0 < (3:ℕ)^b := by positivity
  omega
end LM13

-- LM14 / LM14.lean
namespace LM14
section
variable {P M R : Type} (ok : P → Prop) (eval : P → M → Option R)
  (t : P) (S : Set M) (m : M)
def agreesOn (x : R) := ∀ p, ok p → (∀ s ∈ S, eval p s = eval t s) → eval p m = some x

theorem consensus_iff {x : R} (h : eval t m = some x) :
    agreesOn ok eval t S m x ↔
    ∀ p, ok p → eval p m ≠ eval t m → ∃ s ∈ S, eval p s ≠ eval t s := by
  constructor
  · intro a p hp ne
    by_contra! e
    exact ne ((a p hp e).trans h.symm)
  · intro a p hp e
    rw [← h]
    by_contra ne
    obtain ⟨s,hs,d⟩ := a p hp ne
    exact d (e s hs)

theorem none_blocks (ht : ok t) (h : eval t m = none) (x : R) :
    ¬ agreesOn ok eval t S m x := by
  intro a
  have eq := a t ht (fun _ _ => rfl)
  simp [h] at eq

theorem coverage_mono {T : Set M} (sub : S ⊆ T) (x : R)
    (h : agreesOn ok eval t S m x) : agreesOn ok eval t T m x :=
  fun p hp e => h p hp (fun s hs => e s (sub hs))
end

open Consensus
section
variable {R : Type} [DecidableEq R]
theorem erase_unseen (f : R → Bool) (r : R) (p : List R)
    (h : pick f p ≠ some r) : pick f (p.erase r) = pick f p := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    by_cases e : a = r
    · subst a
      cases hr : f r <;> simp_all [pick]
    · rw [List.erase_cons_tail (by simpa using e)]
      cases ha : f a <;> simp_all [pick]

omit [DecidableEq R] in
theorem append_hidden (f : R → Bool) (p q : List R) (h : pick f p ≠ none) :
    pick f (p ++ q) = pick f p := by
  induction p with
  | nil => exact False.elim (h rfl)
  | cons a p ih => cases ha : f a <;> simp_all [pick]

def trace (ask : List (Option R) → R → Bool) (p : List R) :
    Nat → List (Option R) → List (Option R)
  | 0, _ => []
  | n+1, hist =>
    let y := pick (ask hist) p
    y :: trace ask p n (y :: hist)

omit [DecidableEq R] in
theorem trace_stable (ask : List (Option R) → R → Bool) (p q : List R)
    (n : Nat) (hist : List (Option R))
    (h : ∀ f, pick f p ∈ trace ask p n hist → pick f q = pick f p) :
    trace ask q n hist = trace ask p n hist := by
  induction n generalizing hist with
  | zero => rfl
  | succ n ih =>
    simp only [trace] at h ⊢
    rw [h (ask hist) (by simp)]
    exact congrArg (_ :: ·) (ih _ (fun f hf => h f (List.mem_cons_of_mem _ hf)))

theorem erase_trace (ask : List (Option R) → R → Bool) (p : List R)
    (n : Nat) (r : R) (h : some r ∉ trace ask p n []) :
    trace ask (p.erase r) n [] = trace ask p n [] := by
  apply trace_stable
  exact fun f hf => erase_unseen f r p (fun e => h (e ▸ hf))

omit [DecidableEq R] in
theorem append_trace (ask : List (Option R) → R → Bool) (p q : List R)
    (n : Nat) (h : none ∉ trace ask p n []) :
    trace ask (p ++ q) n [] = trace ask p n [] := by
  apply trace_stable
  exact fun f hf => append_hidden f p q (fun e => h (e ▸ hf))
end

open _root_.LM14.Fiber
abbrev Triple := Nat × Nat × Nat
def gap (t : Triple) := t.2.1 - t.2.2
def shrink (q : Bool) (t : Triple) : Triple :=
  let c := collapse q t.2.1 t.2.2
  (t.1,c,c)

theorem zero_modal {Y : Type} [DecidableEq Y] (D : Finset Triple)
    (view : Triple → Y) (q : Bool)
    (ordered : ∀ t ∈ D, t.2.2 ≤ t.2.1)
    (closed : ∀ t ∈ D, shrink q t ∈ D)
    (stable : ∀ t ∈ D, view (shrink q t) = view t) (y : Y) (k : Nat) :
    (D.filter fun t => view t = y ∧ gap t = k).card ≤
    (D.filter fun t => view t = y ∧ gap t = 0).card := by
  apply Finset.card_le_card_of_injOn (shrink q)
  · intro t ht
    obtain ⟨h,hv,_⟩ := Finset.mem_filter.mp ht
    exact Finset.mem_filter.mpr ⟨closed t h,(stable t h).trans hv,by simp [gap,shrink]⟩
  · intro t ht u hu e
    obtain ⟨h,_,hk⟩ := Finset.mem_filter.mp ht
    obtain ⟨j,_,jk⟩ := Finset.mem_filter.mp hu
    have a := slice_injective q _ _ _ _ (ordered t h) (ordered u j)
      (hk.trans jk.symm) (congrArg (fun w : Triple => w.2.1) e)
    have hfst := congrArg Prod.fst e
    exact Prod.ext hfst (Prod.ext a.1 a.2)

theorem no_decoder {X Y Z : Type} (view : X → Y) (target : X → Z)
    (x y : X) (e : view x = view y) (d : target x ≠ target y) :
    ¬ ∃ f : Y → Z, ∀ u, f (view u) = target u := by
  rintro ⟨f,h⟩
  exact d ((h x).symm.trans ((congrArg f e).trans (h y)))

namespace Budget
open Erasure
def misses (tol : Nat) (w : Word4) : Nat :=
  let (a,b,c,d) := w
  let bad := fun v : Int => if v.natAbs ≤ tol then 0 else 1
  bad (27*a-9*b-3*c-d-29) + bad (27*b-9*c-3*d+a-999) + bad (27*c-9*d+3*a+b+33)
def nearest (t : Nat) := words.filter (fun w => misses t w == 1)
def feasible (swap : Bool) :=
  words.any (fun w => decide (misses (if swap then 1 else 0) w ≤ if swap then 0 else 1))
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000
theorem minimum_one : ∀ t ∈ [0,1], words.all (fun w => decide (1 ≤ misses t w)) = true := by
  simp only [List.mem_cons,List.not_mem_nil,or_false]
  intro t ht
  rcases ht with rfl | rfl <;> decide +kernel
theorem same_nearest : nearest 0 = [(1,0,-1,1)] ∧ nearest 1 = [(1,0,-1,1)] := by decide +kernel
theorem different_decision : feasible false = true ∧ feasible true = false := by decide +kernel
theorem witness_insufficient :
    ¬ ∃ f : List Word4 → Bool, ∀ b : Bool, f (nearest (if b then 1 else 0)) = feasible b := by
  apply no_decoder _ _ false true
  · exact same_nearest.1.trans same_nearest.2.symm
  · simp [different_decision.1,different_decision.2]
end Budget
end LM14
namespace LM14
section
variable {R : Type} [DecidableEq R]
omit [DecidableEq R] in
theorem trace_length (ask : List (Option R) → R → Bool) (p : List R)
    (n : Nat) (h : List (Option R)) : (trace ask p n h).length = n := by
  induction n generalizing h <;> simp_all [trace]

theorem adaptive_lower (ask : List (Option R) → R → Bool) (p : List R)
    (n : Nat) (distinct : p.Nodup)
    (separates : ∀ q : List R, q.Nodup → trace ask q n [] = trace ask p n [] → q = p) :
    p.length ≤ n ∧ ((∃ r : R, r ∉ p) → p.length + 1 ≤ n) := by
  have sub : p.map some ⊆ trace ask p n [] := by
    intro a ha
    obtain ⟨r,hr,rfl⟩ := List.mem_map.mp ha
    by_contra h
    have he := separates _ (distinct.erase r) (erase_trace ask p n r h)
    have hl := congrArg List.length he
    rw [List.length_erase_of_mem hr] at hl
    have hp := List.length_pos_of_mem hr
    omega
  have nd : (p.map some).Nodup := distinct.map (by intro a b h; exact Option.some.inj h)
  constructor
  · simpa [trace_length] using nd.length_le_of_subset sub
  · rintro ⟨r,hr⟩
    have hn : none ∈ trace ask p n [] := by
      by_contra h
      have hn' : (p ++ [r]).Nodup := by
        simp [List.nodup_append,distinct]
        exact fun a ha e => hr (e ▸ ha)
      have eq := separates _ hn' (append_trace ask p [r] n h)
      simpa using congrArg List.length eq
    have nd' : (none :: p.map some).Nodup := by simp [nd]
    have sub' : none :: p.map some ⊆ trace ask p n [] := List.cons_subset.mpr ⟨hn,sub⟩
    simpa [trace_length] using nd'.length_le_of_subset sub'
end
end LM14
namespace LM14
open Consensus
variable {R : Type} [DecidableEq R]
def fresh (hist : List (Option R)) (r : R) := decide (some r ∉ hist)
theorem next_fresh (done rest : List R) (h : (done ++ rest).Nodup) :
    pick (fresh (done.reverse.map some)) (done ++ rest) = rest.head? := by
  have skip : ∀ (l : List R), l ⊆ done →
      pick (fresh (done.reverse.map some)) (l ++ rest) =
      pick (fresh (done.reverse.map some)) rest := by
    intro l
    induction l with
    | nil => simp
    | cons a l ih =>
      intro hl
      have ha := hl (List.mem_cons_self ..)
      simp [pick,fresh,ha]
      simpa using ih (fun b hb => hl (List.mem_cons_of_mem a hb))
  rw [skip done (by exact fun _ ha => ha)]
  cases rest with
  | nil => rfl
  | cons r rs =>
    have hn : r ∉ done := fun hr => (List.nodup_append.mp h).2.2 r hr r (by simp) rfl
    simp [pick,fresh,hn]

theorem adaptive_read (n : Nat) (done rest : List R) (h : (done ++ rest).Nodup) :
    (trace fresh (done ++ rest) n (done.reverse.map some)).filterMap id = rest.take n := by
  induction n generalizing done rest with
  | zero => simp [trace]
  | succ n ih =>
    rw [trace,next_fresh done rest h]
    cases rest with
    | nil =>
      have empty : ∀ k (hist : List (Option R)), done.reverse.map some ⊆ hist →
          (trace fresh done k hist).filterMap id = [] := by
        intro k
        induction k with
        | zero => simp [trace]
        | succ k ind =>
          intro hist sub
          have z : pick (fresh hist) done = none := by
            suffices ∀ l : List R, l ⊆ done → pick (fresh hist) l = none from this done (by simp)
            intro l
            induction l with
            | nil => intro _; rfl
            | cons a l step =>
              intro hl
              have ha : some a ∈ hist := sub (by simp [hl (List.mem_cons_self ..)])
              simp [pick,fresh,ha]
              exact step (fun b hb => hl (List.mem_cons_of_mem a hb))
          rw [trace,z]
          exact ind _ (fun _ ha => List.mem_cons_of_mem _ (sub ha))
      simpa using empty n (none :: done.reverse.map some) (fun _ ha => List.mem_cons_of_mem _ ha)
    | cons r rs =>
      have e := ih (done ++ [r]) rs (by simpa using h)
      simpa using e

theorem adaptive_upper (p q : List R) (hp : p.Nodup) (hq : q.Nodup) (n : Nat)
    (enough : p.length < n ∨ (p.length ≤ n ∧ ∀ r : R, r ∈ p))
    (eq : trace fresh q n [] = trace fresh p n []) : q = p := by
  have a : (trace fresh p n []).filterMap id = p.take n := by
    simpa using adaptive_read n [] p hp
  have b : (trace fresh q n []).filterMap id = q.take n := by
    simpa using adaptive_read n [] q hq
  have le : p.length ≤ n := enough.elim Nat.le_of_lt And.left
  rw [eq,a,List.take_of_length_le le] at b
  have l : q.length ≤ n := by
    rcases enough with h | ⟨_,all⟩
    · have len := congrArg List.length b
      rw [List.length_take] at len
      omega
    · exact le_trans (hq.length_le_of_subset (fun r _ => all r)) le
  rw [List.take_of_length_le l] at b
  exact b.symm
end LM14

#print axioms LM13.cube_cancel_three
#print axioms LM13.recoverNum
#print axioms LM13.State.mult
#print axioms LM13.interior
#print axioms LM13.value_step
#print axioms LM13.unique_den
#print axioms LM13.value_injective
#print axioms LM13.growth
#print axioms LM13.recover
#print axioms LM13.program_injective
#print axioms LM13.factor_iff
#print axioms LM13.collision
#print axioms LM13.cache_safe
#print axioms LM13.teaching_iff
#print axioms LM13.policy_count
#print axioms LM13.positive_unique
#print axioms LM13.three_lessons
#print axioms LM13.witness_bound
#print axioms LM13.two_with_default
#print axioms LM13.choice_unresolved
#print axioms LM13.antichain
#print axioms LM13.frontier
#print axioms LM13.minimal_routes
#print axioms LM13.raw_frontier
#print axioms LM13.fixed_width
#print axioms LM13.stage_budget
#print axioms LM13.eight_stages
#print axioms LM13.six_orders
#print axioms LM13.no_uniform_budget
#print axioms LM14.Consensus.one
#print axioms LM14.Consensus.zero
#print axioms LM14.Consensus.hidden
#print axioms LM14.Diagnostic.distinguish
#print axioms LM14.Diagnostic.collision
#print axioms LM14.Diagnostic.need_both
#print axioms LM14.Diagnostic.trace_distinguish
#print axioms LM14.Fiber.interval
#print axioms LM14.Fiber.preserve
#print axioms LM14.Fiber.slice_injective
#print axioms LM14.Erasure.fourSolutions
#print axioms LM14.Erasure.threeSolutions
#print axioms LM14.Erasure.fourCounts
#print axioms LM14.Erasure.threeCounts
#print axioms LM14.Erasure.noDecoder
#print axioms LM14.consensus_iff
#print axioms LM14.none_blocks
#print axioms LM14.coverage_mono
#print axioms LM14.erase_unseen
#print axioms LM14.append_hidden
#print axioms LM14.trace_stable
#print axioms LM14.erase_trace
#print axioms LM14.append_trace
#print axioms LM14.zero_modal
#print axioms LM14.no_decoder
#print axioms LM14.Budget.minimum_one
#print axioms LM14.Budget.same_nearest
#print axioms LM14.Budget.different_decision
#print axioms LM14.Budget.witness_insufficient
#print axioms LM14.trace_length
#print axioms LM14.adaptive_lower
#print axioms LM14.next_fresh
#print axioms LM14.adaptive_read
#print axioms LM14.adaptive_upper
