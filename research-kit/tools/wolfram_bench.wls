(* Synthetic local benchmarks. Never load a paper or contact the cloud. *)
$HistoryLength = 0;
vars = {x0,x1,x2,x3,x4};
u[j_Integer] := If[Abs[j] <= 4, vars[[Abs[j]+1]], 0];
system4 = Prepend[Table[Total[Table[u[j] u[i-j], {j,-4,4}]]-u[i], {i,0,3}],
                  Total[Table[u[j], {j,-4,4}]]-1];
base = 1+x+y+z+x y+y z-x z;
dim = 220;
mat = Table[Mod[37 i^2+17 j^2+i j+3 i,101]-50,{i,dim},{j,dim}]+12000 IdentityMatrix[dim];
rhs = Table[i^2+3,{i,dim}];
SetAttributes[bench, HoldRest];
bench[name_,expr_,check_] := Module[{out, dt, times={}, signature, first},
  Do[
    ClearSystemCache[];
    {dt,out}=AbsoluteTiming[expr];
    signature=check[out];
    If[k==1, first=signature, If[signature=!=first, Print["Inconsistent result"]; Exit[2]]];
    AppendTo[times,dt], {k,3}];
  Print["RESULT ",ExportString[{name,times,first},"RawJSON","Compact"->True]]];
Print["Wolfram ",$Version];
bench["Katsura-4",GroebnerBasis[system4,vars,MonomialOrder->Lexicographic],
  Function[g,Module[{p=SelectFirst[g,FreeQ[#,x0|x1|x2|x3]&]},
    {Length[g],Exponent[p,x4],ToString[Cancel[(p/.x4->1)/Coefficient[p,x4,16]],InputForm]}]]];
bench["Expansion",Expand[base^16],
  Function[p,{Length[CoefficientRules[p,{x,y,z}]],Coefficient[Coefficient[Coefficient[p,x,6],y,7],z,8],
    p/.{x->2,y->1,z->3}}]];
bench["Rational solve",LinearSolve[mat,rhs],
  Function[v,{mat.v===rhs,Mod[Numerator[First[v]],1000003],Mod[Denominator[First[v]],1000003]}]];
bench["Bessel zeros",Table[N[BesselJZero[17,j],70],{j,1,20}],
  Function[v,Map[ToString[Round[# 10^50],InputForm]&,v]]];
