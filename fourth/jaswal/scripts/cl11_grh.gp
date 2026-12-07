default(nbthreads,1);
read("output/fields11_data.gp");
foreach([["54a1",K54a1],["96a1",K96a1],["864a1",K864a1],["864b1",K864b1],["864c1",K864c1]], it, my(b=bnfinit(it[2],1)); print("p=11 ", it[1], ": class number under GRH = ", b.no, ", cyc ", b.cyc));
