import React from "react";
import { AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";

// RATING ROW: three cards side by side. Each card pops in on its moment, then a verdict chip stamps on under it.
// Use it when the person rates or compares three things out loud.
// Canvas 800 x 320. A verdict is the person's own opinion in their own words ("Skip", "Worth it"), never a made-up score.

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  cardColor: "#1A1A1A",     // the three cards
  textColor: "#FFFFFF",     // the name on each card
  accentColor: "#FFFFFF",   // the verdict chips
  onAccentColor: "#111111", // the words on the chips
  font: "Inter",
};
// ===== THE WORDS: the three things and the person's verdict on each (empty verdict = no chip) =====
const TEXT = { label1: "One", label2: "Two", label3: "Three", verdict1: "", verdict2: "", verdict3: "" };
// ===== TIMING, in seconds from the start of this graphic: beat = the card, vbeat = its verdict =====
const TIMING = { beat1: 0, beat2: 0.5, beat3: 1, vbeat1: 1.6, vbeat2: 2.1, vbeat3: 2.6 };

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

export default function RatingRow({ item }) {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const props = item.props || {};
  const time = frame / fps;
  const total = durationInFrames / fps;
  const font = or(props.font, LOOK.font);
  const fadeOut = interpolate(time, [Math.max(0, total - 0.2), total], [1, 0], { ...CLAMP, easing: Easing.in(Easing.cubic) });
  const accent = or(props.accentColor, LOOK.accentColor);

  const wrap = { position: "absolute", left: 28, top: 30, width: 744, display: "flex", gap: 18, opacity: fadeOut };
  const keep = (value, fallback) => (value === undefined ? fallback : value);
  const cards = [
    { key: "card1", label: keep(props.label1, TEXT.label1), verdict: keep(props.verdict1, TEXT.verdict1), beat: Number(or(props.beat1, TIMING.beat1)), vbeat: Number(or(props.vbeat1, TIMING.vbeat1)) },
    { key: "card2", label: keep(props.label2, TEXT.label2), verdict: keep(props.verdict2, TEXT.verdict2), beat: Number(or(props.beat2, TIMING.beat2)), vbeat: Number(or(props.vbeat2, TIMING.vbeat2)) },
    { key: "card3", label: keep(props.label3, TEXT.label3), verdict: keep(props.verdict3, TEXT.verdict3), beat: Number(or(props.beat3, TIMING.beat3)), vbeat: Number(or(props.vbeat3, TIMING.vbeat3)) },
  ];
  const nodes = cards.map((c) => {
    const label = c.label;
    const verdict = c.verdict;
    const beat = c.beat;
    const vbeat = c.vbeat;
    const pop = spring({ frame: frame - beat * fps, fps, config: { damping: 13, stiffness: 190, mass: 0.6 } });
    const opacity = interpolate(time, [beat, beat + 0.1], [0, 1], CLAMP);
    const stamp = interpolate(time, [vbeat, vbeat + 0.25], [0, 1], { ...CLAMP, easing: Easing.out(Easing.back(2)) });
    const stampOpacity = interpolate(time, [vbeat, vbeat + 0.08], [0, 1], CLAMP);
    const stamped = time >= vbeat && verdict;
    const col = { width: 236, display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: opacity, transform: "translateY(" + interpolate(pop, [0, 1], [24, 0]) + "px) scale(" + interpolate(pop, [0, 1], [0.7, 1]) + ")" };
    const card = {
      width: 236, height: 170, boxSizing: "border-box", borderRadius: 34, backgroundColor: or(props.cardColor, LOOK.cardColor),
      border: "4px solid " + (stamped ? accent : "rgba(255,255,255,0.12)"), boxShadow: "0 14px 36px rgba(0,0,0,0.45)",
      display: "flex", alignItems: "center", justifyContent: "center", padding: "0 14px",
    };
    const labelStyle = { fontFamily: font, fontWeight: 800, fontSize: 40, lineHeight: 1.1, letterSpacing: -0.5, textAlign: "center", color: or(props.textColor, LOOK.textColor), overflowWrap: "break-word", minWidth: 0 };
    const chip = {
      height: 60, padding: "0 22px", borderRadius: 30, backgroundColor: accent, display: "flex", alignItems: "center",
      fontFamily: font, fontWeight: 800, fontSize: 30, lineHeight: 1, color: or(props.onAccentColor, LOOK.onAccentColor), whiteSpace: "nowrap",
      boxShadow: "0 8px 20px rgba(0,0,0,0.4)", opacity: stampOpacity, transform: "scale(" + (1.6 - 0.6 * stamp) + ") rotate(" + (-8 + 8 * stamp) + "deg)",
    };
    const chipNode = verdict ? <div style={chip}>{verdict}</div> : null;
    return (
      <div key={c.key} style={col}>
        <div style={card}><div style={labelStyle}>{label}</div></div>
        {chipNode}
      </div>
    );
  });

  return (
    <AbsoluteFill>
      <div style={wrap}>{nodes}</div>
    </AbsoluteFill>
  );
}
