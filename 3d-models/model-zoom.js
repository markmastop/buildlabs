function voegModelzoomToe(controls, camera, canvas, herstel) {
  const groep = document.createElement('div');
  groep.className = 'model-zoom';
  groep.setAttribute('role', 'group');
  groep.setAttribute('aria-label', 'Modelzoom');

  function zoom(factor) {
    if (!controls.enabled || !controls.enableZoom) return;
    controls.dispatchEvent({ type: 'start' });
    if (camera.isOrthographicCamera) {
      camera.zoom = Math.max(controls.minZoom, Math.min(controls.maxZoom, camera.zoom * factor));
      camera.updateProjectionMatrix();
      controls.dispatchEvent({ type: 'change' });
    } else {
      const afstand = camera.position.distanceTo(controls.target);
      const nieuw = Math.max(controls.minDistance, Math.min(controls.maxDistance, afstand / factor));
      if (afstand > 0) camera.position.lerp(controls.target, 1 - nieuw / afstand);
    }
    controls.update();
    controls.dispatchEvent({ type: 'end' });
  }

  for (const [tekst, label, actie] of [
    ['−', 'Verkleinen', () => zoom(1 / 1.2)],
    ['+', 'Vergroten', () => zoom(1.2)],
    ['Herstel weergave', 'Herstel weergave', herstel],
  ]) {
    const knop = document.createElement('button');
    knop.type = 'button';
    knop.textContent = tekst;
    knop.setAttribute('aria-label', label);
    knop.title = label;
    knop.addEventListener('click', actie);
    groep.append(knop);
  }
  canvas.parentElement.append(groep);

  canvas.addEventListener('wheel', event => {
    // De standaardwielbediening van OrbitControls zou ook gewoon scrollen onderscheppen.
    event.stopImmediatePropagation();
    if (!(event.ctrlKey || event.metaKey) || !event.deltaY) return;
    event.preventDefault();
    const pixels = event.deltaY * (event.deltaMode === 1 ? 16 : event.deltaMode === 2 ? canvas.clientHeight : 1);
    zoom(Math.exp(-Math.max(-120, Math.min(120, pixels)) * .002));
  }, { capture: true, passive: false });
}
