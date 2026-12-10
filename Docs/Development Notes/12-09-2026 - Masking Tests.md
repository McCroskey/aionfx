Process:

To import from Inkscape to Lightburn and preserve layers you need to download the palette from https://docs.lightburnsoftware.com/legacy/LayerColors and put it in your palette directory.  In inkscape, organize your file into layers that are sanely named.  Once your design is done, select the entire layer and set the stroke color to one of the layer colors from the palette. (TODO: get screenshot from latest Inkscape). Lightburn uses the colors instead of metadata to perform the layer separation on its end.  It's kinda clever but also really annoying since you can't see the graphics in true color, which is a deal-breaker for the dye sub and DTF routes.

In Lightburn, set the origin to User and select the center radio button so the origin is in the middle. Create a non-output reference square larger than the SVG graphics.  This will force Lightburn to keep the origin at the center of the square, instead of calculating the centroid from the irregular edges of the graphics. Lock the reference square so it can't move. Then import the Inkscape SVG. Before doing anything else, group all the paths from the SVG in lightburn.  This prevents accidental moving about of the parts.  Then select the SVG, followed by the reference square, and h-align and v-align them.  At this point the origin marks from the SVG should be identical to the origin of the Lightburn job.

Adjust the cut speed and power for masking tape.  50mm/sec and 30% power worked okay to ablate.

The easiest way to get things aligned without a jig is to use a center origin on the pedal.  Use a T square to mark off two midpoints on the short and long axis of the pedal masking tape and then draw a small crosshatch in the middle. Use the focusing jig's circular part to roughly center the laser over the X.  Then use the pulse button to see where it lands.  Micro-adjust until you're close.

Result: Don't do the above.  Invest in a jig. Better results, significantly lower blood pressure. (TODO: Import picture of borked pedal masks and appropriately profane GIF)

The jig approach requires that there be absolute touch points on the jig and laser cutter to contact.  The problem with using an edge alignment jig that references on the laser bed is that the laser bed is a wear surface, and it might vary by 1mm the next time someone swaps it out.  Use contacts with the metal frame outside the bed.  This requires that the bed be lowered enough for the jig to contact it. Also, the offsets you use in Lightburn are particular to the laser cutter you're using it on. For now, stick to Mongo.

Headaches:

How do I ensure the absolute position in Lightburn lines up with the jig? Best guess is a template into which I import pedal SVG and set the X and Y pos to known coordinate.  Probably should put the coordinate as non-output text in the Lightburn file itself.

How do I improve on focus? I should get 1mm kerf but masking tape looked like garbage. Also should explore text settings in lightburn to see what renders better.

Side jacks need tape but there's no way to direct etch onto the pedals with laser.  Probably need to put it on cardboard, cut at low low power, then peel and apply. Not as big an issue as there's no graphics to align with other than on top.

Are the Aion specified holes large enough to account for some wiggle room on component size and alignment issues?

Conclusions:

* Milling machine is definitely preferable, as you dial in the coordinates to within a thousandth of an inch. Laser mask is horseshoes and hand grenades.
* Resolution of the kerf is probably too low for anything but large-print text and saltwater etching.
* Top and left edge pressure was insufficient to ensure consistent alignment

Next steps:

* Spray paint mask for saltwater etching
* Kapton tape mask for 2-stage powder coat
* Direct laser melting of powder coat in ablated areas
* 3D printed adapter plates for various pedal and panel types
 