# Wormhole

**[wormhole.cahidarda.com](https://wormhole.cahidarda.com)**

A ray-traced wormhole you can fly through, orbit and spiral around, in one HTML file. Works on phones, including steering with the phone's motion sensors.

Every pixel's light path is traced through an [Ellis wormhole](https://en.wikipedia.org/wiki/Ellis_wormhole), the same kind of geometry used for the wormhole in *Interstellar*. Nothing is a painted effect: the disc of the other universe, the rings of bent starlight and the second, mirrored images of objects all come out of the light paths.

## Controls

- **Straight / Orbit / Spiral**: fly through the throat, circle it at a fixed distance, or circle while falling through.
- **Play**: pause and resume.
- **Focus**: keep the throat centred. Tapping the edge arrow does the same.
- **Motion**: look around by moving your phone.
- **Grid**: draw coordinate lines on both skies, to see how each sky is folded.
- **The hourglass**: the wormhole's embedding diagram. Drag the dot to move anywhere along it.

URL parameters: `?l=4` (start at 4 throat radii; negative is the other side), `mode=orbit|spiral`, `focus=1`, `grid=1`.

## How it works

The metric is ds² = −dt² + dl² + (b² + l²) dΩ². By symmetry each light ray stays in a plane, so for the camera's position the page integrates the ray equations (RK4, step size proportional to r) for 1024 viewing angles on the CPU:

    dl/dλ = p,  dp/dλ = h² l / r⁴,  dφ/dλ = h / r²,  r² = b² + l²

Each ray ends in one of the two universes at some sky angle. The table goes to the GPU as a texture, and a fragment shader looks up every pixel's angle and draws that universe's procedural sky there. Orbiting is the skies turning around the throat, so it needs no extra tracing.

No build step, no dependencies: open `index.html`. It needs WebGL2.
