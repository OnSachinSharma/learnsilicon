// Basic circuits. Free to use.
module gates(input a, b, output y_and, y_or, y_nand, y_nor, y_xor, y_xnor);
  assign y_and  = a & b;
  assign y_or   = a | b;
  assign y_nand = ~(a & b);
  assign y_nor  = ~(a | b);
  assign y_xor  = a ^ b;
  assign y_xnor = ~(a ^ b);
endmodule

module half_adder(input a, b, output sum, carry);
  assign sum   = a ^ b;
  assign carry = a & b;
endmodule

module full_adder(input a, b, cin, output sum, cout);
  assign sum  = a ^ b ^ cin;
  assign cout = (a & b) | (cin & (a ^ b));
endmodule

module adder4(input [3:0] a, b, input cin, output [3:0] sum, output cout);
  assign {cout, sum} = a + b + cin;
endmodule

module full_subtractor(input a, b, bin, output diff, bout);
  assign diff = a ^ b ^ bin;
  assign bout = (~a & b) | (bin & ~(a ^ b));
endmodule

module mux4(input [3:0] d, input [1:0] sel, output y);
  assign y = d[sel];
endmodule

module decoder2to4(input [1:0] in, input en, output [3:0] y);
  assign y = en ? (4'b0001 << in) : 4'b0000;
endmodule

module priority_encoder4(input [3:0] in, output reg [1:0] y, output valid);
  always @* begin
    if      (in[3]) y = 2'd3;
    else if (in[2]) y = 2'd2;
    else if (in[1]) y = 2'd1;
    else            y = 2'd0;
  end
  assign valid = |in;
endmodule

module comparator4(input [3:0] a, b, output gt, eq, lt);
  assign gt = a > b;
  assign eq = a == b;
  assign lt = a < b;
endmodule

module d_ff(input clk, rst, d, output reg q);
  always @(posedge clk)
    if (rst) q <= 1'b0;
    else     q <= d;
endmodule

module t_ff(input clk, rst, t, output reg q);
  always @(posedge clk)
    if (rst)    q <= 1'b0;
    else if (t) q <= ~q;
endmodule

module jk_ff(input clk, rst, j, k, output reg q);
  always @(posedge clk)
    if (rst) q <= 1'b0;
    else case ({j, k})
      2'b00: q <= q;
      2'b01: q <= 1'b0;
      2'b10: q <= 1'b1;
      2'b11: q <= ~q;
    endcase
endmodule

module counter4(input clk, rst, en, output reg [3:0] count);
  always @(posedge clk)
    if (rst)     count <= 4'd0;
    else if (en) count <= count + 4'd1;
endmodule

module shift_reg4(input clk, rst, in, output reg [3:0] q);
  always @(posedge clk)
    if (rst) q <= 4'd0;
    else     q <= {q[2:0], in};
endmodule
