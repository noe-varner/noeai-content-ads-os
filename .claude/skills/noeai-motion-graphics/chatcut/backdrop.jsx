import React from "react";
import { AbsoluteFill } from "remotion";

// BACKDROP: a plain full-screen background with an optional grid of small dots.
// Canvas 1080 x 1920. It goes on a track UNDER the other graphics, for a moment with no camera on screen
// (for example behind a screenshot). It does not move, so it needs no timing.

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  colorTop: "#1A1A1A",     // the fill at the top
  colorBottom: "#1A1A1A",  // the fill at the bottom; the same as the top = one flat colour
  dotColor: "#3A3A3A",     // the dots
  showDots: true,
};

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);

export default function Backdrop({ item }) {
  const props = item.props || {};
  const top = or(props.colorTop, LOOK.colorTop);
  const bottom = or(props.colorBottom, LOOK.colorBottom);
  const fill = { backgroundImage: "linear-gradient(180deg, " + top + " 0%, " + bottom + " 100%)" };
  const dots = { backgroundImage: "radial-gradient(" + or(props.dotColor, LOOK.dotColor) + " 1.4px, transparent 1.6px)", backgroundSize: "34px 34px", opacity: 0.6 };
  const dotsNode = or(props.showDots, LOOK.showDots) ? <AbsoluteFill style={dots} /> : null;
  return (
    <AbsoluteFill style={fill}>
      {dotsNode}
    </AbsoluteFill>
  );
}
