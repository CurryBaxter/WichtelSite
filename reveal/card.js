function ring(audio) {
  const start = audio.currentTime;
  [659.25, 830.61, 987.77].forEach((frequency, index) => {
    const tone = audio.createOscillator();
    const volume = audio.createGain();
    const at = start + index * 0.1;
    tone.frequency.value = frequency;
    volume.gain.setValueAtTime(0.001, at);
    volume.gain.exponentialRampToValueAtTime(0.085, at + 0.012);
    volume.gain.exponentialRampToValueAtTime(0.001, at + 0.55);
    tone.connect(volume).connect(audio.destination);
    tone.start(at);
    tone.stop(at + 0.57);
    if (index === 2) tone.onended = () => audio.close();
  });
}

export default function ({ parentElement, data, setTriggerValue }) {
  const button = parentElement.querySelector("button");
  const sound = parentElement.querySelector("input");
  const scene = parentElement.querySelector(".scene");
  let timer;
  let audio;
  button.disabled = !data.giver;
  try { sound.checked = localStorage.getItem("wichteln.klang") !== "aus"; } catch {}
  sound.onchange = () => {
    try { localStorage.setItem("wichteln.klang", sound.checked ? "an" : "aus"); } catch {}
  };

  button.onclick = () => {
    button.disabled = true;
    sound.disabled = true;
    scene.classList.add("opening");
    if (sound.checked && window.AudioContext) {
      try {
        audio = new AudioContext();
        audio.resume().catch(() => {});
      } catch {}
    }
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    timer = setTimeout(() => {
      if (audio?.state === "running") {
        ring(audio);
        audio = null; // The final note closes its context after ringing out.
      }
      setTriggerValue("drawn", data.giver);
    }, reduced ? 0 : 1000);
  };
  return () => {
    clearTimeout(timer);
    if (audio) audio.close().catch(() => {});
    scene.classList.remove("opening");
    sound.disabled = false;
  };
}
