"""Small degrees satisfying the two inequalities with v=0."""
for k, bound, expected in [(1,13,[(9,7),(13,10)]), (2,18,[(13,5),(18,7)])]:
    pairs = [(d,m) for d in range(1,bound+1) for m in range(1,d//k+1)
             if 4*k*m > 3*d and 5*k*m <= 4*d-k]
    assert pairs == expected
    for d,m in pairs:
        simple_counts = [s for s in range(5-2*k) if k*(5*m-3)<=4*d-8+2*s]
        assert simple_counts == [4-2*k]
    print("Point degree",k,"through degree",bound,"pairs",pairs,"simple sites",4-2*k)
