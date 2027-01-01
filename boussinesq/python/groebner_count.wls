(* Count the solutions of a zero-dimensional polynomial system by an exact Groebner basis.
   Called by groebner_count.py, optional. Input: a JSON file with vars, polys and modulus (0 for rational numbers).
   The count is the number of monomials that no leading monomial of the graded reverse lexicographic basis divides. *)
input = Import[Last[$ScriptCommandLine], "RawJSON"];
vars = ToExpression[input["vars"]];
polys = ToExpression[input["polys"]];
p = input["modulus"];
order = MonomialOrder -> DegreeReverseLexicographic;
basis = If[p > 0, GroebnerBasis[polys, vars, order, Modulus -> p], GroebnerBasis[polys, vars, order]];
lead = Exponent[First[MonomialList[#, vars, "DegreeReverseLexicographic"]], vars] & /@ basis;
n = Length[vars];
(* A power of every variable must occur among the leading monomials. Otherwise the number is infinite. *)
finite = And @@ Table[AnyTrue[lead, Total[#] == #[[i]] &], {i, n}];
standardQ[m_] := NoneTrue[lead, AllTrue[m - #, NonNegative] &];
(* Every standard monomial of degree k + 1 is a variable times one of degree k. *)
layer = {ConstantArray[0, n]};
count = 0;
While[finite && layer =!= {},
  layer = Select[layer, standardQ];
  count += Length[layer];
  layer = Union[Flatten[Table[m + UnitVector[n, i], {m, layer}, {i, n}], 1]]];
Print[ExportString[<|"finite" -> finite, "count" -> count, "basis" -> Length[basis]|>, "RawJSON", "Compact" -> True]];
