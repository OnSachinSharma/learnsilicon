// Tries every input of the combinational circuits, and every state and input of the clocked ones.
module tb;
  integer i, s, errors = 0, checks = 0;
  task check(input ok, input [159:0] name);
    begin checks = checks + 1; if (ok !== 1'b1) begin errors = errors + 1; $display("FAIL %0s i=%0d", name, i); end end
  endtask
  reg [8:0] v; reg clk = 0, rst = 0; always #5 clk = ~clk;
  wire g1,g2,g3,g4,g5,g6, hs,hc, fs,fc, sd,sb, m, pv, gt,eq,lt, ac; wire [3:0] as, dy, cnt, sh; wire [1:0] py; wire dq,tq,jq;
  gates u0(v[0],v[1],g1,g2,g3,g4,g5,g6);
  half_adder u1(v[0],v[1],hs,hc);
  full_adder u2(v[0],v[1],v[2],fs,fc);
  adder4 u3(v[3:0],v[7:4],v[8],as,ac);
  full_subtractor u4(v[0],v[1],v[2],sd,sb);
  mux4 u5(v[3:0],v[5:4],m);
  decoder2to4 u6(v[1:0],v[2],dy);
  priority_encoder4 u7(v[3:0],py,pv);
  comparator4 u8(v[3:0],v[7:4],gt,eq,lt);
  d_ff u9(clk,rst,v[0],dq); t_ff u10(clk,rst,v[0],tq); jk_ff u11(clk,rst,v[0],v[1],jq);
  counter4 u12(clk,rst,v[0],cnt); shift_reg4 u13(clk,rst,v[0],sh);
  integer a, b, c, p; reg [3:0] ec, es; reg ed, et, ej;
  initial begin
    for (i = 0; i < 512; i = i + 1) begin
      v = i; #1; a = v[3:0]; b = v[7:4]; c = v[8];
      check({ac,as} == a + b + c, "adder4");
      if (i < 256) check({gt,eq,lt} == (a > b ? 4 : a == b ? 2 : 1), "comparator4");
      if (i < 64) check(m == ((v[3:0] >> v[5:4]) & 1), "mux4");
      if (i < 16) begin p = v[3] ? 3 : v[2] ? 2 : v[1] ? 1 : 0; check(py == p && pv == (i != 0), "priority_encoder4"); end
      if (i < 8) begin
        check({fc,fs} == v[0] + v[1] + v[2], "full_adder");
        check(v[0]-v[1]-v[2] == sd-2*sb, "full_subtractor");
        check(dy == (v[2] ? 1 << v[1:0] : 0), "decoder2to4"); end
      if (i < 4) begin check({hc,hs} == v[0] + v[1], "half_adder");
        check({g1,g2,g3,g4,g5,g6} == {i==3, i!=0, i!=3, i==0, i==1||i==2, i==0||i==3}, "gates"); end
    end
    @(negedge clk); rst = 1; v = 0; @(negedge clk); rst = 0; ec=0; es=0; ed=0; et=0; ej=0;
    check({dq,tq,jq,cnt,sh} == 0, "reset");
    for (i = 0; i < 2000; i = i + 1) begin
      v = $random(s); rst = ($random(s) & 31) == 0;
      if (rst) begin ec=0; es=0; ed=0; et=0; ej=0; end
      else begin ec = ec + v[0]; es = es*2 + v[0]; ed = v[0]; et = et ^ v[0]; ej = (v[0] & ~ej) | (~v[1] & ej); end
      @(negedge clk);
      check(dq === ed, "d_ff"); check(tq === et, "t_ff"); check(jq === ej, "jk_ff"); check(cnt === ec, "counter4"); check(sh === es, "shift_reg4");
    end
    $display("%0d checks, %0d errors", checks, errors); $finish;
  end
  initial s = 1;
endmodule
