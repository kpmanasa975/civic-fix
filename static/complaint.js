document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('complaint-form');
  if (!form) return;
  const message = document.getElementById('complaint-form-message');
  const suggestion = document.getElementById('category-suggestion');
  const title = document.getElementById('complaint-title');
  const description = document.getElementById('complaint-description');
  const category = document.getElementById('complaint-category');
  const locationControls = window.CivicLocations.initialize(form);
  let editedCategory = false;
  let suggestionTimer;
  let activeClientToken = null;
  let submissionInProgress = false;
  let submissionConfirmed = false;

  function formPayload() {
    const data = new FormData(form);
    const payload = {};
    data.forEach((value, key) => {
      if (key !== 'photo' && typeof value === 'string') payload[key] = value;
    });
    payload.source = 'web';
    return payload;
  }

  function saveDraft() {
    const payload = formPayload();
    delete payload.client_token;
    window.CivicOffline.saveDraft('web-complaint', payload).catch((error) => {
      message.textContent = 'Could not save your draft on this device: ' + error.message;
    });
  }

  async function restoreDraft() {
    try {
      const saved = await window.CivicOffline.loadDraft('web-complaint');
      if (!saved) return;
      await locationControls.ready;
      Object.entries(saved).forEach(([key, value]) => {
        const field = form.elements.namedItem(key);
        if (field && key !== 'photo' && key !== 'district' && key !== 'taluk') field.value = value;
      });
      if (saved.district) {
        locationControls.district.value = saved.district;
        await locationControls.loadTaluks(saved.taluk);
      }
      if (saved.category) category.value = saved.category;
      message.textContent = 'Your saved draft was restored from this device. It has not been submitted.';
    } catch (error) {
      message.textContent = 'Could not restore the saved draft: ' + error.message;
    }
  }

  async function suggestCategory() {
    const text = (title.value + ' ' + description.value).trim();
    if (text.length < 5) return;
    try {
      const response = await fetch('/api/suggest', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text })
      });
      if (!response.ok) throw new Error('Suggestion request failed (' + response.status + ').');
      const result = await response.json();
      if (!editedCategory && result.category && Array.from(category.options).some((item) => item.value === result.category)) {
        category.value = result.category;
      }
      suggestion.textContent = 'Suggested: ' + (window.CivicI18n.category(result.category) || 'Other')
        + ' · ' + window.CivicI18n.text('priority_' + String(result.priority || 'low').toLowerCase())
        + '. You can change this.';
    } catch (error) {
      if (navigator.onLine) suggestion.textContent = 'Category suggestion unavailable. Choose a category manually.';
      else suggestion.textContent = 'Offline: category suggestion will be available when you reconnect.';
    }
  }

  function showQueued(result) {
    message.textContent = 'Saved on this device as a draft. It is not server-confirmed and will sync when online and signed in.';
    if (result && result.reference) message.textContent += ' Reference after synchronization: ' + result.reference + '.';
  }

  async function queueLocally(payload, photo) {
    try {
      await window.CivicOffline.enqueue(payload, photo);
      await window.CivicOffline.deleteDraft('web-complaint');
      showQueued();
      return true;
    } catch (error) {
      message.textContent = 'Could not save the report locally: ' + error.message;
      return false;
    }
  }

  async function submit(event) {
    event.preventDefault();
    if (submissionInProgress || submissionConfirmed) return;
    if (!form.reportValidity()) return;
    submissionInProgress = true;
    const submitButton = form.querySelector('button[type="submit"]');
    submitButton.disabled = true;
    activeClientToken = activeClientToken || window.CivicOffline.newToken();
    const payload = formPayload();
    payload.client_token = activeClientToken;
    const photo = form.elements.namedItem('photo').files[0] || null;
    if (!navigator.onLine) {
      submissionConfirmed = await queueLocally(payload, photo);
      return;
    }
    const body = new FormData();
    Object.entries(payload).forEach(([key, value]) => body.append(key, value));
    if (photo) body.append('photo', photo);
    message.textContent = 'Submitting…';
    try {
      const response = await fetch('/api/complaints', { method: 'POST', body, credentials: 'same-origin' });
      const result = await response.json();
      if (response.status === 401) {
        if (await queueLocally(payload, photo)) {
          message.textContent += ' Log in to synchronize this saved report.';
          submissionConfirmed = true;
        }
        return;
      }
      if (response.status >= 500) {
        submissionConfirmed = await queueLocally(payload, photo);
        return;
      }
      if (!response.ok) throw new Error(result.error || 'The report could not be submitted.');
      await window.CivicOffline.deleteDraft('web-complaint');
      message.textContent = 'Server-confirmed · ' + result.reference + '.';
      submissionConfirmed = true;
      if (result.duplicate_of) {
        message.textContent += ' Grouped with similar open report CF-' + String(result.duplicate_of).padStart(6, '0') + '.';
      }
      window.setTimeout(() => window.location.assign('/'), 1200);
    } catch (error) {
      if (error instanceof TypeError || !navigator.onLine) {
        submissionConfirmed = await queueLocally(payload, photo);
      } else {
        message.textContent = error.message;
      }
    } finally {
      submissionInProgress = false;
      if (!submissionConfirmed) submitButton.disabled = false;
    }
  }

  title.addEventListener('input', () => {
    window.clearTimeout(suggestionTimer);
    suggestionTimer = window.setTimeout(suggestCategory, 450);
    saveDraft();
  });
  description.addEventListener('input', () => {
    window.clearTimeout(suggestionTimer);
    suggestionTimer = window.setTimeout(suggestCategory, 450);
    saveDraft();
  });
  category.addEventListener('change', () => {
    editedCategory = true;
    saveDraft();
  });
  form.addEventListener('input', saveDraft);
  form.addEventListener('change', saveDraft);
  form.addEventListener('submit', submit);
  document.getElementById('complaint-gps').addEventListener('click', () => {
    const status = document.getElementById('complaint-gps-message');
    if (!navigator.geolocation) {
      status.textContent = 'Location is not supported by this browser. Enter the village manually.';
      return;
    }
    status.textContent = 'Requesting location permission…';
    navigator.geolocation.getCurrentPosition(async (position) => {
      form.elements.namedItem('latitude').value = position.coords.latitude;
      form.elements.namedItem('longitude').value = position.coords.longitude;
      status.textContent = 'Current coordinates added. Finding address…';
      try {
        const location = await window.CivicLocations.reverseGeocode(position.coords.latitude, position.coords.longitude);
        if (location.district) {
          locationControls.district.value = location.district;
          await locationControls.loadTaluks(location.taluk || '');
        }
        const village = form.elements.namedItem('village');
        if (location.village && !village.value.trim()) village.value = location.village;
        const address = form.elements.namedItem('address');
        if (location.address && !address.value.trim()) address.value = location.address;
        status.textContent = location.fallback
          ? location.message
          : 'Address detected. Edit the district, taluk or village if needed.';
      } catch (error) {
        status.textContent = 'Coordinates added, but address lookup failed: ' + error.message;
      }
      saveDraft();
    }, (error) => {
      status.textContent = error.code === error.PERMISSION_DENIED
        ? 'Location permission was denied. You can enter the village manually.'
        : 'Could not determine location. Enter the village manually.';
    }, { enableHighAccuracy: true, timeout: 15000, maximumAge: 0 });
  });
  restoreDraft();
});
