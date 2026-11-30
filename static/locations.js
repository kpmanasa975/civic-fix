(function () {
  const initialized = new WeakMap();

  async function fetchOptions(url) {
    const response = await fetch(url, { credentials: 'same-origin' });
    if (!response.ok) throw new Error('Location list could not be loaded.');
    return response.json();
  }

  function option(label, value) {
    const item = document.createElement('option');
    item.value = value || '';
    item.textContent = label;
    return item;
  }

  function initialize(form) {
    if (initialized.has(form)) return initialized.get(form);
    const district = form.querySelector('[data-location-district]') || form.querySelector('#district');
    const taluk = form.querySelector('[data-location-taluk]') || form.querySelector('#taluk');
    const message = form.querySelector('[data-location-message]');
    if (!district || !taluk) return null;

    async function loadTaluks(selectedValue) {
      const selectedDistrict = district.value;
      taluk.replaceChildren(option('Select taluk', ''));
      taluk.disabled = true;
      if (!selectedDistrict) return;
      try {
        const values = await fetchOptions('/api/taluks/' + encodeURIComponent(selectedDistrict));
        if (district.value !== selectedDistrict) return;
        values.forEach((value) => taluk.appendChild(option(value, value)));
        taluk.disabled = false;
        if (selectedValue && values.includes(selectedValue)) taluk.value = selectedValue;
        if (message) message.textContent = '';
      } catch (error) {
        if (message) message.textContent = error.message + ' You can retry when online.';
        console.error('Unable to load taluks:', error);
      }
    }

    district.replaceChildren(option('Select district', ''));
    district.disabled = true;
    const ready = fetchOptions('/api/districts').then((values) => {
      values.forEach((value) => district.appendChild(option(value, value)));
      district.disabled = false;
      if (district.dataset.selected && values.includes(district.dataset.selected)) {
        district.value = district.dataset.selected;
        return loadTaluks(taluk.dataset.selected).then(() => values);
      }
      if (message) message.textContent = '';
      return values;
    }).catch((error) => {
      if (message) message.textContent = error.message + ' Connect to the internet to choose a district.';
      console.error('Unable to load districts:', error);
      return [];
    });
    district.addEventListener('change', () => loadTaluks());
    const controls = { district, taluk, loadTaluks, ready };
    initialized.set(form, controls);
    return controls;
  }

  window.CivicLocations = {
    initialize,
    async reverseGeocode(latitude, longitude) {
      const response = await fetch('/api/reverse-geocode?latitude=' + encodeURIComponent(latitude)
        + '&longitude=' + encodeURIComponent(longitude), { credentials: 'same-origin' });
      const result = await response.json();
      if (!response.ok) throw new Error(result.error || 'Address lookup failed.');
      return result;
    },
    initializeAll() {
      document.querySelectorAll('form').forEach(initialize);
    }
  };
  document.addEventListener('DOMContentLoaded', window.CivicLocations.initializeAll);
})();
