import React from "react";
import { AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";

// POP-IN CARD: a rounded card with a title and one line under it. It pops in, holds, fades out.
// Canvas 800 x 240. The card itself is 720 x 180 in the middle; the rest is empty room for the pop.
// Every value below can also be passed as a property with the same name (see properties.json).

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  cardColor: "#1A1A1A",   // the card
  textColor: "#FFFFFF",   // the title
  mutedColor: "#C4C4C4",  // the line under the title
  accentColor: "#FFFFFF", // the thin bar on the left edge
  font: "Inter",
};
// ===== THE WORDS: always the person's own words, never invented =====
const TEXT = {
  title: "Your title",
  line: "One short line",  // empty = no second line
};
// ===== TIMING, in seconds from the start of this graphic =====
const TIMING = { appearAt: 0 };

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

export default function PopCard({ item }) {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const props = item.props || {};
  const time = frame / fps;
  const total = durationInFrames / fps;
  const appearAt = Number(or(props.appearAt, TIMING.appearAt));
  const title = props.title === undefined ? TEXT.title : props.title;
  const line = props.line === undefined ? TEXT.line : props.line;
  const font = or(props.font, LOOK.font);

  const pop = spring({ frame: frame - appearAt * fps, fps, config: { damping: 13, stiffness: 180, mass: 0.7 } });
  const fadeIn = interpolate(time, [appearAt, appearAt + 0.1], [0, 1], CLAMP);
  const fadeOut = interpolate(time, [Math.max(0, total - 0.2), total], [1, 0], { ...CLAMP, easing: Easing.in(Easing.cubic) });
  const scale = interpolate(pop, [0, 1], [0.8, 1]);

  const card = {
    position: "absolute", left: 40, top: 30, width: 720, height: 180, boxSizing: "border-box",
    borderRadius: 36, backgroundColor: or(props.cardColor, LOOK.cardColor), boxShadow: "0 16px 44px rgba(0,0,0,0.45)",
    display: "flex", alignItems: "center", padding: "0 36px 0 0", overflow: "hidden",
    opacity: fadeIn * fadeOut, transform: "scale(" + scale + ")",
  };
  const bar = { width: 14, alignSelf: "stretch", backgroundColor: or(props.accentColor, LOOK.accentColor), flex: "none", marginRight: 30 };
  const col = { display: "flex", flexDirection: "column", justifyContent: "center", gap: 8, minWidth: 0 };
  const titleStyle = { fontFamily: font, fontWeight: 800, fontSize: 52, lineHeight: 1.1, letterSpacing: -1, color: or(props.textColor, LOOK.textColor), overflowWrap: "break-word" };
  const lineStyle = { fontFamily: font, fontWeight: 500, fontSize: 34, lineHeight: 1.15, color: or(props.mutedColor, LOOK.mutedColor), overflowWrap: "break-word" };
  const lineNode = line ? <div style={lineStyle}>{line}</div> : null;

  return (
    <AbsoluteFill>
      <div style={card}>
        <div style={bar} />
        <div style={col}>
          <div style={titleStyle}>{title}</div>
          {lineNode}
        </div>
      </div>
    </AbsoluteFill>
  );
}
