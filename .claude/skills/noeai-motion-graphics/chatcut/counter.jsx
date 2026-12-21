import React from "react";
import { AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";

// COUNTER: a number that counts up (or down) on a card, with a label under it.
// Canvas 700 x 300. The card is 620 x 240 in the middle.
// Three looks (the "style" property): 1 = number over label, pops in; 2 = label over number, on the left, rises in;
// 3 = number and label side by side, slides in from the right.
// THE NUMBER MUST BE REAL. It is a number the person gave you or that is on their card. Never make one up,
// and never use it to promise the viewer money or any result.

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  cardColor: "#1A1A1A",
  textColor: "#FFFFFF",   // the number
  mutedColor: "#C4C4C4",  // the label
  font: "Inter",
  style: "1",
};
// ===== THE WORDS AND THE NUMBER: the person's own =====
const TEXT = {
  from: 0,          // where the count starts
  to: 0,            // where it ends: THEIR number
  prefix: "",       // goes before the number
  suffix: "",       // goes after the number, for example "%"
  label: "Your label",
};
// ===== TIMING, in seconds from the start of this graphic =====
const TIMING = { appearAt: 0, countAt: 0.2, countSeconds: 1 };

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

const group = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ",");

export default function Counter({ item }) {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const props = item.props || {};
  const time = frame / fps;
  const total = durationInFrames / fps;
  const appearAt = Number(or(props.appearAt, TIMING.appearAt));
  const countAt = Number(or(props.countAt, TIMING.countAt));
  const countSeconds = Math.max(0.01, Number(or(props.countSeconds, TIMING.countSeconds)));
  const from = Number(or(props.from, TEXT.from));
  const to = Number(or(props.to, TEXT.to));
  const prefix = props.prefix === undefined ? TEXT.prefix : props.prefix;
  const suffix = props.suffix === undefined ? TEXT.suffix : props.suffix;
  const label = props.label === undefined ? TEXT.label : props.label;
  const font = or(props.font, LOOK.font);
  const style = String(or(props.style, LOOK.style));

  const pop = spring({ frame: frame - appearAt * fps, fps, config: { damping: 13, stiffness: 180, mass: 0.7 } });
  const fadeIn = interpolate(time, [appearAt, appearAt + 0.1], [0, 1], CLAMP);
  const fadeOut = interpolate(time, [Math.max(0, total - 0.2), total], [1, 0], { ...CLAMP, easing: Easing.in(Easing.cubic) });
  const progress = interpolate(time, [countAt, countAt + countSeconds], [0, 1], { ...CLAMP, easing: Easing.out(Easing.cubic) });
  const value = Math.round(from + (to - from) * progress);

  const card = {
    position: "absolute", left: 40, top: 30, width: 620, height: 240, boxSizing: "border-box",
    borderRadius: 40, backgroundColor: or(props.cardColor, LOOK.cardColor), boxShadow: "0 16px 44px rgba(0,0,0,0.45)",
    display: "flex", flexDirection: style === "2" ? "column-reverse" : style === "3" ? "row" : "column",
    alignItems: style === "2" ? "flex-start" : "center", justifyContent: "center", gap: style === "3" ? 26 : 6, padding: style === "2" ? "0 44px" : "0 30px",
    opacity: fadeIn * fadeOut,
    transform: style === "2" ? "translateY(" + interpolate(pop, [0, 1], [70, 0]) + "px)"
      : style === "3" ? "translateX(" + interpolate(pop, [0, 1], [180, 0]) + "px)"
      : "scale(" + interpolate(pop, [0, 1], [0.8, 1]) + ")",
  };
  const numStyle = { fontFamily: font, fontWeight: 900, fontSize: style === "3" ? 96 : 112, lineHeight: 1.1, letterSpacing: -3, color: or(props.textColor, LOOK.textColor), whiteSpace: "nowrap", fontVariantNumeric: "tabular-nums" };
  const labelStyle = { fontFamily: font, fontWeight: 600, fontSize: 36, lineHeight: 1.15, color: or(props.mutedColor, LOOK.mutedColor), textAlign: style === "1" ? "center" : "left", overflowWrap: "break-word", minWidth: 0 };
  const labelNode = label ? <div style={labelStyle}>{label}</div> : null;

  return (
    <AbsoluteFill>
      <div style={card}>
        <div style={numStyle}>{prefix + group(value) + suffix}</div>
        {labelNode}
      </div>
    </AbsoluteFill>
  );
}
