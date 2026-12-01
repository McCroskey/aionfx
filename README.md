This repository contains layouts for the various AionFX pedals I'm currently building. Hopefully you can use them to save some time when doing your own pedal graphics.

Each pedal folder has a copy of the AionFX PDF build instructions, plus an Inkscape SVG layout consisting of four layers:

* Design Rules
* Drill Guides
* Knob Guides
* Front Panel Artwork

This SVG is tailored to my process for building pedal graphics, which is centered around using a CO2 laser and Lightburn on a powder-coated enclosure.  The general process is:

1. Tape off top of enclosure using masking tape
1. Place the enclosure onto the pedal jig in the laser cutter
1. Burn the Drill Guides layer into the tape
1. Head over to the drill press and drill and deburr
1. Sandblast the enclosure and clean with acetone. Let dry thoroughly
1. Powder coat the undercoat layer
1. Place the enclosure back on the pedal jig
1. Burn the Front Panel Artwork in a first pass to remove the powder coat
1. Wipe down the burned bits with isopropyl alcohol and dry
1. Infill the burned areas with contrasting powder coat color
1. Place back on jig and burn the Front Panel Artwork layer at a power low enough to melt the infill powder coating

The design rules layer is intended to aid the layout process. Most 125B enclosures have a useless area around the edge where the chamfer and wall thickness are.  Set the Safety Border to an offset that buys you enough room for your particular components.  The other element in the design rules layer is the origin.  Aion uses a center-origin system of coordinates for their PDFs that is slightly backwards from Inkscape's in that the vertical axis is flipped.  When laying out a new enclosure, you can duplicate an existing hole and move it.  Then select the origin, followed by the hole, and use Inkscape's Transform function (Shift-Ctrl-M) to move relative to the origin.   

The knob guides are intended to provide you visual references for the knob's circumference.  I use MXR-style knobs from [LoveMySwitches] (https://lovemyswitches.com/mxr-in-color-fluted-knob-with-set-screw-19mm-od/) with a 19mm OD. Once you have your drill guides and knob guides placed, you can then route your artwork around them.

The drill guides eliminate a lot of the head-scratching at the drill press.  Use a center punch on the + in the middle of each drill hole. Each guide should have the bit size burned into the tape, which eliminates the "crap, what size is that hole again??" moments at the drill press.

The artwork layer can be applied in a couple of different ways.  I'm experimenting with infilled powder coating, but you can just as easily use the layer for dye sublimation printing, screen printing, waterslide decals, or Cermark spray.  