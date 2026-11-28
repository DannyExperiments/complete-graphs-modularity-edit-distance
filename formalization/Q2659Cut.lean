import Std
namespace ModularityAudit
/-- Let a and b count internal edges and c crossing edges in a bipartition.
This is the numerator after multiplying modularity by four times m squared. -/
theorem numerator (a b c : Int) :
    4*(a+b+c)*(a+b) - (2*a+c)^2 - (2*b+c)^2 = 2*(4*a*b-c^2) := by
  grind
theorem positive_iff (a b c : Int) :
    0 < 4*(a+b+c)*(a+b) - (2*a+c)^2 - (2*b+c)^2 ↔ c^2 < 4*a*b := by
  rw [numerator]
  omega
#print axioms numerator
#print axioms positive_iff
end ModularityAudit
