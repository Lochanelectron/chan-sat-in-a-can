// Nonfunctional packaging review, no release or steering geometry.
$fn=100;
module envelope(){hull(){translate([0,0,4]) cylinder(d=132,h=1);translate([0,0,8]) cylinder(d=140,h=344);translate([0,0,355]) cylinder(d=132,h=1);}}
module volume(z,h,c){color(c,.75)translate([0,0,z])cylinder(d=125,h=h);}
color("silver",.15) envelope();
volume(10,35,"gray"); // impact protection
volume(50,100,"royalblue"); // enclosed avionics & power
volume(155,125,"orange"); // secondary storage allocation
volume(285,60,"green"); // primary storage allocation
