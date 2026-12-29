const group = document.getElementById("fourier-listen");
const status = group.querySelector("[role=status]");
let audio, source;
group.addEventListener("click", async (event) => {
  const button = event.target.closest("button[data-tone]");
  if (!button) return;
  const choice = button.dataset.tone;
  try {
    audio ??= new AudioContext();
    await audio.resume();
    if (source) source.stop();
    const clip = audio.createBuffer(1, 8000, 8000);
    const samples = clip.getChannelData(0);
    for (let i = 0; i < samples.length; i++) {
      const angle = 2 * Math.PI * i / 8000;
      const low = choice === "high" ? 0 : Math.sin(440 * angle);
      const high = choice === "low" ? 0 : 0.5 * Math.sin(1200 * angle);
      samples[i] = 0.12 * (low + high);
    }
    const next = audio.createBufferSource();
    source = next;
    next.buffer = clip;
    next.playbackRate.value = choice === "half" ? 0.5 : 1;
    next.connect(audio.destination);
    next.onended = () => {
      next.disconnect();
      if (source === next) { source = null; status.textContent = ""; }
    };
    const label = button.textContent.trim();
    status.textContent = "Spiller " + label[0].toLowerCase() + label.slice(1);
    next.start();
  } catch {
    status.textContent = "Kunne ikke spille av lyden. Du kan følge de samme tonene i figuren under.";
  }
});
