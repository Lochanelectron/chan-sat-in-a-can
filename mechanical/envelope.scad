// Non-flight packaging model: all dimensions in millimetres.
// Visual reference only; not a structural or deployment assembly.
$fn=120;
d=140; h=360; wall=2;
module band(z, height, col) {color(col,0.65) translate([0,0,z]) cylinder(d=d-2*wall-3,h=height-1);}
color([0.6,0.6,0.65],0.18) difference(){cylinder(d=d,h=h);translate([0,0,-1]) cylinder(d=d-2*wall,h=h+2);}
band(0,40,"gray");band(40,75,"gold");band(115,80,"royalblue");band(195,45,"green");band(240,120,"orange");
